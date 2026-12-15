/**
 * Stage | Mechanism | Tag | Requirements
 * REGISTER | Install Pi's before_agent_start hook | [mandatory] | R1
 * PROMPT | Append SDD context and OpenAI dispatch rules | [mandatory] | R1, R2
 *
 * R1: When Pi loads the extension, the factory registers the prompt hook.
 * R2: While the OpenAI session is active, the hook names the implementation role for each file scope.
 * CLOSED: The named object export failed Pi's factory check. Pi's native retrieval
 * and spec-gate extensions own the tool integrations.
 * Preconditions: Pi loads extension factories; the party renderer publishes Fighter and Ranger.
 * Failure modes: Without pi-subagents the model cannot dispatch either role.
 */

import type { ExtensionAPI } from "@earendil-works/pi-coding-agent";

const harnessContext = `You are operating under the SDD (Spec-Driven Development) harness.
Use the installed skill retrieval and spec gate. Verify the spec phase before implementation.
When memory tools are available, pass absolute workspace_root and session_id; search then open_memory before citing. After a verified outcome, call memory_feedback with an outcome ID and an evidence reference. Keep task state session-scoped and abstain without source evidence. Pass workspace_root to list_todos when available.`;

const fileScopeRouting = `You are the Dispatcher. Route work and track verification.
Use pi-subagents to dispatch fighter for planned single-file implementation. Dispatch ranger for decomposition, coordinated multi-file implementation, tier-2 support, and acceptance. Give each role the objective, assigned files, and verification command. Use its configured model and thinking level.`;

/** Require: Pi supplies the extension API. Guarantee: each turn receives the applicable harness context. */
export default function installHarness(pi: ExtensionAPI): void {
  pi.on("before_agent_start", (event, context) => {
    const isDispatcher = context.model?.provider === "openai" && context.model.id === "gpt-6-luna";
    return { systemPrompt: [event.systemPrompt, harnessContext, ...(isDispatcher ? [fileScopeRouting] : [])].join("\n\n") };
  });
}
