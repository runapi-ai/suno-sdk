package ai.runapi.suno.types;

import com.fasterxml.jackson.annotation.JsonCreator;

/** Model slug for cover audio operations. */
public final class CoverAudioModel extends SunoValue {
  /** suno-v6 model slug. */
  public static final CoverAudioModel SUNO_V6 = new CoverAudioModel("suno-v6");
  /** suno-v6-mini model slug. */
  public static final CoverAudioModel SUNO_V6_MINI = new CoverAudioModel("suno-v6-mini");
  /** suno-v6-wild model slug. */
  public static final CoverAudioModel SUNO_V6_WILD = new CoverAudioModel("suno-v6-wild");

  /** Creates a model value from a literal model slug. */
  @JsonCreator
  public CoverAudioModel(String value) {
    super(value);
  }
}
