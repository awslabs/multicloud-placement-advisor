/**
 * The accept button at the foot of each Review & Adjust section (factors, requirements, gravity), used by
 * pages/ReviewAdjust. It turns amber while the section still holds unvalidated (⚠) values.
 */
import type { FC } from 'react';
import Button from '@cloudscape-design/components/button';

interface AcceptSectionButtonProps {
  /** Whether the section has been accepted. */
  accepted: boolean;
  /** How many ⚠ values in the section are still unvalidated (not changed by the user, not accepted). */
  openUnvalidated: number;
  /** The section, lower case: "factors", "requirements", "gravity". */
  section: string;
  /** The label once accepted, e.g. "Factors accepted". */
  acceptedLabel: string;
  disabled: boolean;
  onAccept: () => void;
}

/**
 * A Review & Adjust section's accept button. While the section is not accepted and any ⚠ value is still
 * unvalidated, the button reads "Accept unvalidated <section>" and is wrapped in an amber style; clicking it
 * accepts those values as they are. Otherwise it reads "Accept <section>", or the accepted label once accepted.
 * @param props the section's state and accept action
 * @returns the button
 */
const AcceptSectionButton: FC<AcceptSectionButtonProps> = ({ accepted, openUnvalidated, section, acceptedLabel, disabled, onAccept }) => {
  const unvalidated = !accepted && openUnvalidated > 0;
  const button = (
    <Button
      variant={accepted ? 'normal' : 'primary'}
      iconName={accepted ? 'status-positive' : undefined}
      onClick={onAccept}
      disabled={disabled}
    >
      {accepted ? acceptedLabel : unvalidated ? `Accept unvalidated ${section}` : `Accept ${section}`}
    </Button>
  );
  return unvalidated
    ? <span className="accept-unvalidated" data-testid="accept-unvalidated">{button}</span>
    : button;
};

export default AcceptSectionButton;
