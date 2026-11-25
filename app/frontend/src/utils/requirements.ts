/* Results lists the requirements an accepted result ACTIVATED. An accepted result carries every
   configured requirement (the ones not activated have applicable false and no links); those are not findings. */

/** The activated requirements of a result (applicable is not false). */
export const activatedRequirements = <T extends { applicable: boolean }>(requirements: T[] | undefined): T[] =>
  (requirements ?? []).filter((requirement) => requirement.applicable);
