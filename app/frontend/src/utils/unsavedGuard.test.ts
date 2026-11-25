/* Tests the unsaved-changes guard with window.confirm mocked. */
import { describe, it, expect, vi, afterEach } from 'vitest';
import { setUnsavedGuard, confirmDiscardUnsaved } from './unsavedGuard';

afterEach(() => {
  setUnsavedGuard(null);
  vi.restoreAllMocks();
});

describe('unsavedGuard', () => {
  it('allows navigation again once the guard is cleared', () => {
    setUnsavedGuard('pending');
    setUnsavedGuard(null);
    const confirmSpy = vi.spyOn(window, 'confirm');
    expect(confirmDiscardUnsaved()).toBe(true);
    expect(confirmSpy).not.toHaveBeenCalled();
  });

  it('allows navigation without a confirm when nothing is pending', () => {
    const confirmSpy = vi.spyOn(window, 'confirm');
    expect(confirmDiscardUnsaved()).toBe(true);
    expect(confirmSpy).not.toHaveBeenCalled();
  });

  it('prompts and blocks navigation when the user declines', () => {
    setUnsavedGuard('Leave without saving?');
    const confirmSpy = vi.spyOn(window, 'confirm').mockReturnValue(false);
    expect(confirmDiscardUnsaved()).toBe(false);
    expect(confirmSpy).toHaveBeenCalledWith('Leave without saving?');
  });

  it('prompts and allows navigation when the user accepts', () => {
    setUnsavedGuard('Leave without saving?');
    vi.spyOn(window, 'confirm').mockReturnValue(true);
    expect(confirmDiscardUnsaved()).toBe(true);
  });
});
