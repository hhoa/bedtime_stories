import 'dart:convert';
import 'dart:developer';

import 'package:dartz/dartz.dart';
import 'package:flutter/foundation.dart';
import 'package:flutter/services.dart';
import 'package:bedtime_stories/core/models/child_profile.dart';
import 'package:bedtime_stories/core/models/failures.dart';
import 'package:bedtime_stories/core/utils/app_constants.dart';
import 'package:bedtime_stories/features/stories/data/models/story_model.dart';
import 'package:bedtime_stories/features/stories/domain/entities/story.dart';
import 'package:bedtime_stories/features/stories/domain/repositories/story_repository.dart';

/// Phase 1: stories bundled under `assets/stories/<id>/story.json`, listed in
/// `assets/stories/index.json`. Replaced by a Firestore repository later.
///
/// The index (written by `tool/wire_story.py`) also carries each story's
/// list entry under `meta`, so a list is one small file: on web every other
/// file is a download, and the story files are only needed to play.
final class AssetStoryRepository implements StoryRepository {
  AssetStoryRepository({AssetBundle? bundle}) : _bundle = bundle ?? rootBundle;

  final AssetBundle _bundle;
  final Map<String, Story> _cache = {};
  Future<Map<String, dynamic>>? _index;

  /// Loaded once; a failed load is forgotten so it can be retried.
  Future<Map<String, dynamic>> _loadIndex() => _index ??= () async {
    try {
      final raw = await _bundle.loadString(AppConstants.storyIndexAsset);
      return jsonDecode(raw) as Map<String, dynamic>;
    } catch (_) {
      _index = null;
      rethrow;
    }
  }();

  /// The story's `meta` entry in the index, or null (old index, test
  /// bundle, index not loadable).
  Future<Map<String, dynamic>?> _meta(String id) async {
    try {
      final meta = (await _loadIndex())['meta'];
      return meta is Map<String, dynamic>
          ? meta[id] as Map<String, dynamic>?
          : null;
    } catch (_) {
      return null;
    }
  }

  @override
  Future<Either<Failure, List<StorySummary>>> getStories(
    AppLanguage language, {
    StorySection? section,
  }) async {
    final List<String> ids;
    try {
      ids = ((await _loadIndex())['stories'] as List<dynamic>).cast<String>();
    } catch (e) {
      log('index load failed: $e', name: 'AssetStoryRepository');
      return const Left(NotFoundFailure(AppConstants.storyIndexAsset));
    }

    final stories = <StorySummary>[];
    for (final id in ids) {
      final summary =
          _summary(id, await _meta(id), language) ??
          // No usable entry: read the story itself. Broken stories are
          // skipped rather than hiding all of them.
          (await getStory(id, language)).fold((f) {
            log('skip $id: ${f.message}', name: 'AssetStoryRepository');
            return null;
          }, (story) => story.summary);
      if (summary != null && (section == null || summary.section == section)) {
        stories.add(summary);
      }
    }
    return Right(stories);
  }

  /// A list entry from the index's [meta], or null when it has none or it
  /// can't be read.
  static StorySummary? _summary(
    String id,
    Map<String, dynamic>? meta,
    AppLanguage language,
  ) {
    if (meta == null) return null;
    try {
      final baseDir = '${AppConstants.storiesRoot}/$id';
      final sticker = meta['sticker'] as String?;
      return StorySummary(
        id: id,
        section: StorySection.values.byName(meta['section'] as String),
        title: (meta['title'] as Map<String, dynamic>)[language.name] as String,
        coverAsset: '$baseDir/${meta['cover'] as String}',
        stickerAsset: sticker == null ? null : '$baseDir/$sticker',
      );
    } catch (e) {
      log('bad index entry for $id: $e', name: 'AssetStoryRepository');
      return null;
    }
  }

  @override
  Future<Either<Failure, Story>> getStory(
    String id,
    AppLanguage language,
  ) async {
    final cacheKey = '$id/${language.name}';
    final cached = _cache[cacheKey];
    if (cached != null) return Right(cached);

    final baseDir = '${AppConstants.storiesRoot}/$id';
    final String raw;
    try {
      raw = await _bundle.loadString('$baseDir/story.json');
    } catch (e) {
      return Left(NotFoundFailure('$baseDir/story.json'));
    }

    // Optional: without them every picture is drawn flat and inert. The
    // index says when a story has no hotspots file: asking for a missing
    // file is a wasted download on web.
    final layers = await _optionalJson('$baseDir/images/layers.json');
    final hotspots = (await _meta(id))?['hotspots'] == false
        ? null
        : await _optionalJson('$baseDir/images/hotspots.json');

    try {
      final model = await compute(_parseStory, raw);
      final story = model.toEntity(
        baseDir: baseDir,
        language: language,
        layers: layers,
        hotspots: hotspots,
      );
      _cache[cacheKey] = story;
      return Right(story);
    } on FormatException catch (e) {
      return Left(ParseFailure('$id: ${e.message}'));
    } catch (e) {
      return Left(ParseFailure('$id: $e'));
    }
  }

  Future<Map<String, dynamic>?> _optionalJson(String path) async {
    try {
      return jsonDecode(await _bundle.loadString(path)) as Map<String, dynamic>;
    } catch (_) {
      return null;
    }
  }
}

StoryModel _parseStory(String raw) =>
    StoryModel.fromJson(jsonDecode(raw) as Map<String, dynamic>);
