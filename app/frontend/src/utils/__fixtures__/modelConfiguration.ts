/* Test fixture: the configuration snapshot a result carries (backend analysis_service._model_configuration),
   built from the shipped configuration files in data/ so test results look like the ones the app produces. */
import questions from '../../../../../data/questions.json';
import drivers from '../../../../../data/drivers.json';
import factors from '../../../../../data/factors.json';
import requirements from '../../../../../data/requirements.json';
import modelConfig from '../../../../../data/model_config.json';
import synergies from '../../../../../data/synergies.json';
import type { ModelConfigSnapshot } from '../../types/contracts';

export const MODEL_CONFIGURATION = {
  questions, drivers, factors, requirements, model_config: modelConfig, synergies,
} as unknown as ModelConfigSnapshot;

/** The shipped configuration with only the named drivers: the snapshot of a test result that details only those. */
export const configurationWithDrivers = (driverIds: string[]): ModelConfigSnapshot => ({
  ...MODEL_CONFIGURATION,
  drivers: { ...drivers, drivers: drivers.drivers.filter((driver) => driverIds.includes(driver.id)) },
} as unknown as ModelConfigSnapshot);
