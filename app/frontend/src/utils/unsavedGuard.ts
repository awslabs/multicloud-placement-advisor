/**
 * Minimal cross-component "unsaved changes" flag.
 *
 * The Config page stages its edits locally and commits them with one page-level Save. In-app navigation does
 * not trigger the browser's `beforeunload`, so a page that holds unsaved edits registers a short confirm message
 * here, and the top-navigation handler in App.tsx checks it before routing away. The app uses a plain
 * `BrowserRouter`, so React Router's `useBlocker` (which needs a data router) is not available.
 */

let unsavedMessage: string | null = null;

/** Register (or clear, with null) a pending-unsaved-changes guard message. */
export const setUnsavedGuard = (message: string | null): void => {
  unsavedMessage = message;
};

/**
 * Confirm leaving when there are unsaved edits. Returns true if navigation may
 * proceed (nothing pending, or the user accepted the confirm).
 */
export const confirmDiscardUnsaved = (): boolean => {
  if (unsavedMessage === null) return true;
  return window.confirm(unsavedMessage);
};
