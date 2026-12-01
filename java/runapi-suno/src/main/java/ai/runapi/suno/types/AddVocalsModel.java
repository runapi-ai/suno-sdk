package ai.runapi.suno.types;

import com.fasterxml.jackson.annotation.JsonCreator;

/** Model slug for add vocals operations. */
public final class AddVocalsModel extends SunoValue {
  /** suno-v6 model slug. */
  public static final AddVocalsModel SUNO_V6 = new AddVocalsModel("suno-v6");

  /** Creates a model value from a literal model slug. */
  @JsonCreator
  public AddVocalsModel(String value) {
    super(value);
  }
}
