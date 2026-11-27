import 'package:dartz/dartz.dart';
import 'package:bedtime_stories/core/models/child_profile.dart';
import 'package:bedtime_stories/core/models/failures.dart';
import 'package:bedtime_stories/features/stories/domain/entities/story.dart';

abstract interface class StoryRepository {
  /// Stories the kid may see (phase 1: everything bundled), in [language];
  /// only those of [section] when given. Summaries only: a story's nodes and
  /// pictures load with [getStory], when it is played.
  Future<Either<Failure, List<StorySummary>>> getStories(
    AppLanguage language, {
    StorySection? section,
  });

  Future<Either<Failure, Story>> getStory(String id, AppLanguage language);
}
