package ai.runapi.suno.types;

import com.fasterxml.jackson.annotation.JsonCreator;

/** Model slug for add instrumental operations. */
public final class AddInstrumentalModel extends SunoValue {
  /** suno-v6 model slug. */
  public static final AddInstrumentalModel SUNO_V6 = new AddInstrumentalModel("suno-v6");

  /** Creates a model value from a literal model slug. */
  @JsonCreator
  public AddInstrumentalModel(String value) {
    super(value);
  }
}
