package ai.runapi.suno.types;

import com.fasterxml.jackson.annotation.JsonCreator;

/** Model slug for extend music operations. */
public final class ExtendMusicModel extends SunoValue {
  /** suno-v6 model slug. */
  public static final ExtendMusicModel SUNO_V6 = new ExtendMusicModel("suno-v6");
  /** suno-v6-mini model slug. */
  public static final ExtendMusicModel SUNO_V6_MINI = new ExtendMusicModel("suno-v6-mini");
  /** suno-v6-wild model slug. */
  public static final ExtendMusicModel SUNO_V6_WILD = new ExtendMusicModel("suno-v6-wild");

  /** Creates a model value from a literal model slug. */
  @JsonCreator
  public ExtendMusicModel(String value) {
    super(value);
  }
}
