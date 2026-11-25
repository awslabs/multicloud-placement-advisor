/* Heat-map CSS classes for factor scores on Results and Review & Adjust. The shade is set by the factor total
   in strong answers: one question-factor contribution is at most the factor's configured Large-band max L, so a
   total of L is about one strong answer. */

/**
 * Heat-map class for a factor's total score: below L is "slight", from L "positive"/"negative", from 2L "strong"
 * (L = 10 gives cut-offs at 10 and 20). Results uses it for the question chips on the factor map.
 *
 * @param prefix - 'tile' or 'chip' (the CSS class family).
 * @param score - The factor total (signed).
 * @param largeMax - The factor's configured Large-band max.
 * @returns e.g. 'heatmap-tile--strong-negative'.
 */
export const factorHeatClass = (prefix: 'tile' | 'chip', score: number, largeMax: number): string => {
  if (score >= 2 * largeMax) return `heatmap-${prefix}--strong-positive`;
  if (score >= largeMax) return `heatmap-${prefix}--positive`;
  if (score > 0) return `heatmap-${prefix}--slight-positive`;
  if (score === 0) return `heatmap-${prefix}--neutral`;
  if (score > -largeMax) return `heatmap-${prefix}--slight-negative`;
  if (score > -2 * largeMax) return `heatmap-${prefix}--negative`;
  return `heatmap-${prefix}--strong-negative`;
};

/**
 * Class for a factor tile: green when the factor is favourable to multicloud placement, red when unfavourable,
 * grey at 0; the shade deepens with the size in strong answers (light under L, normal from L, strong from 2L). No amber:
 * a small unfavourable score is still unfavourable. Results (analysis view) and Review & Adjust both use it.
 *
 * @param score - The factor total (signed).
 * @param largeMax - The factor's configured Large-band max.
 * @returns e.g. 'heatmap-tile--light-negative'.
 */
export const factorTileClass = (score: number, largeMax: number): string => {
  if (score >= 2 * largeMax) return 'heatmap-tile--strong-positive';
  if (score >= largeMax) return 'heatmap-tile--positive';
  if (score > 0) return 'heatmap-tile--slight-positive';
  if (score === 0) return 'heatmap-tile--neutral';
  if (score > -largeMax) return 'heatmap-tile--light-negative';
  if (score > -2 * largeMax) return 'heatmap-tile--negative';
  return 'heatmap-tile--strong-negative';
};
