/**
 * The "Ask About This Report" chat panel on pages/Results. Each question goes to POST /api/v1/chat-messages
 * (chatAboutAnalysis) with the recent conversation and the analysis result as context, plus the user's
 * Review & Adjust edits and provider names read from session storage. Replies are rendered as Markdown.
 */
import { useState, useRef, useEffect, type FC } from 'react';
import ReactMarkdown from 'react-markdown';
import { chatAboutAnalysis } from '../api/client';
import type { AnalysisResponse } from '../types';
import type { ReviewEditsWire, WorkloadInfo } from '../types/contracts';
import { readSessionJson } from '../utils/session';
import { displayProviderName } from '../utils/providerDisplay';
import Button from '@cloudscape-design/components/button';
import Input from '@cloudscape-design/components/input';
import Box from '@cloudscape-design/components/box';
import SpaceBetween from '@cloudscape-design/components/space-between';
import Container from '@cloudscape-design/components/container';
import Header from '@cloudscape-design/components/header';
import { useTheme } from '../ThemeContext';

interface Message {
  role: 'user' | 'assistant';
  content: string;
  /** True for a reply from the chat service; shown with an "AI Derived" badge. */
  aiDerived?: boolean;
}

interface Props {
  results: AnalysisResponse;
  isOpen?: boolean;
  onClose?: () => void;
}

const MAX_CHAT_HISTORY_MESSAGES = 20;
const MAX_CHAT_MESSAGE_CHARS = 2000;

/** The example questions. When one target has more gravity than the next, the first question names the two
 *  highest-gravity targets by their display names; otherwise it asks how gravity was calculated. */
const examplePrompts = (results: AnalysisResponse): string[] => {
  const [first, second] = results.provider_gravity?.provider_rankings ?? [];   // highest gravity first
  const ahead = first && second && first.gravity_score > second.gravity_score;
  return [
    ahead
      ? `Why does ${displayProviderName(first.provider)} have more gravity than ${displayProviderName(second.provider)}?`
      : 'How was provider gravity calculated?',
    "What's driving my low resilience score?",
    'What should we improve first?',
    'Explain the migration complexity rating',
  ];
};

/** The chat panel; renders nothing unless `isOpen`. The conversation is held in component state only. */
const ChatDrawer: FC<Props> = ({ results, isOpen: controlledOpen, onClose }) => {
  const isOpen = controlledOpen ?? false;
  const { theme } = useTheme();
  const isDark = theme === 'dark';
  const [messages, setMessages] = useState<Message[]>([]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const messagesEndRef = useRef<HTMLDivElement>(null);

  useEffect(() => { messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' }); }, [messages]);

  /** Send a message (the typed text, or an example) with the last 20 messages of the conversation and the result as context, and add the reply. A failed request adds an apology instead. */
  const send = async (text?: string) => {
    const message = (text ?? input).trim();
    if (!message || loading) return;
    const userMsg: Message = { role: 'user', content: message };
    const updated = [...messages, userMsg];
    setMessages(updated);
    setInput('');
    setLoading(true);
    try {
      const conversationHistory = messages
        .slice(-MAX_CHAT_HISTORY_MESSAGES)
        .map(msg => ({
          role: msg.role,
          content: msg.content.slice(0, MAX_CHAT_MESSAGE_CHARS),
        }));
      // The user's Review & Adjust overrides let the chat answer "what did I change?" and discuss the
      // impact. Inside the context, their numbers also count as grounded for the reply sanitizer.
      const reviewEdits = readSessionJson<ReviewEditsWire>('reviewEdits');
      // The provider names set on Workload Context; the chat names each provider by them.
      const providerLabels = readSessionJson<WorkloadInfo>('workloadInfo')?.providerLabels;
      // The full result, including its configuration snapshot, from which the chat explains the methods.
      const context = {
        ...results,
        ...(reviewEdits ? { review_edits: reviewEdits } : {}),
        ...(providerLabels ? { provider_labels: providerLabels } : {}),
      };
      const { response } = await chatAboutAnalysis(message, conversationHistory, context as AnalysisResponse);
      setMessages([...updated, { role: 'assistant', content: response, aiDerived: true }]);
    } catch {
      setMessages([...updated, { role: 'assistant', content: 'Sorry, something went wrong. Please try again.' }]);
    } finally { setLoading(false); }
  };

  if (!isOpen) return null;

  return (
    <Container
      header={
        <Header
          variant="h2"
          description="Ask questions about your analysis results, scores, gravity, or findings. The AI has full context of your assessment."
          actions={<Button iconName="close" variant="icon" onClick={() => onClose?.()} />}
        >
          Ask About This Report
        </Header>
      }
    >
      <div style={{ display: 'flex', flexDirection: 'column', height: '400px' }}>
        {/* Messages */}
        <div style={{ flex: 1, overflowY: 'auto', marginBottom: 12 }}>
          {messages.length === 0 && (
            <Box textAlign="center" color="text-body-secondary" padding={{ top: 'l' }}>
              <Box variant="p">No messages yet. Type a question below or try one of the examples.</Box>
            </Box>
          )}
          <SpaceBetween size="xs">
            {messages.map((msg, i) => (
              <div key={i} style={{ display: 'flex', justifyContent: msg.role === 'user' ? 'flex-end' : 'flex-start' }}>
                <div style={{
                  maxWidth: '85%', borderRadius: '8px', padding: '10px 14px',
                  background: msg.role === 'user' ? '#0972d3' : isDark ? '#1a2332' : '#f2f3f3',
                  color: msg.role === 'user' ? 'white' : isDark ? '#d1d5db' : '#16191f',
                  fontSize: '14px', lineHeight: '1.5',
                }}>
                  {msg.role === 'user' ? (
                    msg.content
                  ) : (
                    <div className="chat-markdown">
                      {msg.aiDerived && <span className="chat-ai-derived-badge">AI Derived</span>}
                      <ReactMarkdown>{msg.content}</ReactMarkdown>
                    </div>
                  )}
                </div>
              </div>
            ))}
            {loading && (
              <div style={{ display: 'flex', justifyContent: 'flex-start' }}>
                <div style={{ background: isDark ? '#1a2332' : '#f2f3f3', borderRadius: '8px', padding: '10px 14px', fontSize: '14px', color: isDark ? '#8d9bab' : '#6b7280' }}>
                  Thinking...
                </div>
              </div>
            )}
          </SpaceBetween>
          <div ref={messagesEndRef} />
        </div>

        {/* Input */}
        <div style={{ borderTop: '1px solid #e9ebed', paddingTop: 8 }}>
          <div style={{ display: 'flex', gap: 8, marginBottom: 8 }}>
            <div style={{ flex: 1 }}>
              <Input
                value={input}
                onChange={({ detail }) => setInput(detail.value)}
                onKeyDown={({ detail }) => { if (detail.key === 'Enter') send(); }}
                placeholder="Ask a question about your analysis..."
                disabled={loading}
              />
            </div>
            <Button variant="primary" onClick={() => send()} disabled={loading || !input.trim()}>Send</Button>
          </div>

          {/* Example prompts, shown only before the first message. */}
          {messages.length === 0 && (
            <div style={{ display: 'flex', gap: 6, flexWrap: 'wrap' }}>
              {examplePrompts(results).map((prompt, i) => (
                <button
                  key={i}
                  onClick={() => send(prompt)}
                  disabled={loading}
                  style={{
                    fontSize: '12px', padding: '4px 10px', borderRadius: 16,
                    border: '1px solid #e9ebed', background: 'transparent',
                    color: '#0972d3', cursor: 'pointer', whiteSpace: 'nowrap',
                  }}
                >
                  {prompt}
                </button>
              ))}
            </div>
          )}
        </div>
      </div>
    </Container>
  );
};

export default ChatDrawer;
