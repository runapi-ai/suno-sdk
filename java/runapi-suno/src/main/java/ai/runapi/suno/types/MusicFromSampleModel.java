package ai.runapi.suno.types;

import com.fasterxml.jackson.annotation.JsonCreator;

/** Model slug for music-from-sample operations. */
public final class MusicFromSampleModel extends SunoValue {
  /** suno-v6 model slug. */
  public static final MusicFromSampleModel SUNO_V6 = new MusicFromSampleModel("suno-v6");

  /** Creates a model value from a literal model slug. */
  @JsonCreator
  public MusicFromSampleModel(String value) {
    super(value);
  }
}
