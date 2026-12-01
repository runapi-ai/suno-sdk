package ai.runapi.suno.types;

import com.fasterxml.jackson.annotation.JsonCreator;

/** Model slug for text to music operations. */
public final class TextToMusicModel extends SunoValue {
  /** suno-v6 model slug. */
  public static final TextToMusicModel SUNO_V6 = new TextToMusicModel("suno-v6");
  /** suno-v6-mini model slug. */
  public static final TextToMusicModel SUNO_V6_MINI = new TextToMusicModel("suno-v6-mini");
  /** suno-v6-wild model slug. */
  public static final TextToMusicModel SUNO_V6_WILD = new TextToMusicModel("suno-v6-wild");

  /** Creates a model value from a literal model slug. */
  @JsonCreator
  public TextToMusicModel(String value) {
    super(value);
  }
}
