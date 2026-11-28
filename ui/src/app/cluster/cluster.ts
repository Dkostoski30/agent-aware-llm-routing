import { StatusState } from '../ui/status';

/** One vLLM pod of schemas/cluster.v1.json. queue and running are null until the pod's metrics are scraped, so a
 * pod still loading never reads as idle. */
export interface ClusterPod {
  name: string;
  state: StatusState;
  queue: number | null;
  running: number | null;
}

/** The body of the app backend's GET /cluster (P3.11): what Prometheus holds, read with the Grafana panels'
 * queries. cache_pressure is null when no pod is ready or nothing exports the context, so it never reads as 0
 * (P4.11); pressure_warn is the profile's warning value for it. */
export interface ClusterView {
  remaining_work: number;
  active_runs: number;
  cache_pressure: number | null;
  pressure_warn: number;
  poll_seconds: number;
  pods: ClusterPod[];
}

/** The app backend's 503 when Prometheus does not answer: still says when to ask again. */
export interface ClusterDown {
  detail: string;
  poll_seconds: number;
}

export const CLUSTER_API = '/api/cluster';

/** The body of the app backend's GET /cluster/history (P5.4b, schemas/cluster-history.v1.json): the remaining work
 * and the ready pods, one value per step_seconds from the oldest, for RemainingWork's chart; pods_max tops the pod
 * scale. */
export interface ClusterHistory {
  step_seconds: number;
  pods_max: number;
  remaining: number[];
  pods: number[];
}

export const CLUSTER_HISTORY_API = '/api/cluster/history';
