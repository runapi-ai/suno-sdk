package ai.runapi.suno.types;

import com.fasterxml.jackson.annotation.JsonCreator;

/** Model slug for text to sound operations. */
public final class TextToSoundModel extends SunoValue {
  /** suno-v6 model slug. */
  public static final TextToSoundModel SUNO_V6 = new TextToSoundModel("suno-v6");

  /** Creates a model value from a literal model slug. */
  @JsonCreator
  public TextToSoundModel(String value) {
    super(value);
  }
}
