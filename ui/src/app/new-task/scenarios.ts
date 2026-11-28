import { Scenario } from '../ui/scenario-card';

// The three demo scenarios (README: NewTaskScreen), in this order. Each question is the task suite's
// (experiments/task-suite.yaml: group-total, termination-diff, status-1043), which the demo answers with the files
// the runbook attaches (docs/demo-runbook.md), so a picked example works as it stands (P6.2).
export const SCENARIOS: Scenario[] = [
  {
    icon: 'table',
    title: 'CSV analysis',
    prompt: 'What is the total revenue of the North region in sales.csv?',
  },
  {
    icon: 'doc',
    title: 'Contracts',
    prompt:
      'What changed in the termination clause between contract-2025.txt and contract-2026.txt?',
  },
  {
    icon: 'chat',
    title: 'Support',
    prompt: 'What is the status of order 1043?',
  },
];
