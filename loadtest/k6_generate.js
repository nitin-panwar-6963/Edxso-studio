import http from 'k6/http';
import { check, sleep } from 'k6';

export const options = {
  stages: [
    { duration: '30s', target: 20 },
    { duration: '1m', target: 50 },
    { duration: '30s', target: 0 },
  ],
  thresholds: {
    http_req_failed: ['rate<0.05'],
    http_req_duration: ['p(95)<2000'],
  },
};

export default function () {
  const vu = __VU;
  const iter = __ITER;
  const payload = JSON.stringify({
    user_id: `u_load_${vu % 25}`,
    product_name: 'LoadTest Item',
    force_fail_once: iter % 10 === 0,
  });

  const params = {
    headers: {
      'Content-Type': 'application/json',
      'Idempotency-Key': `k6-${vu}-${iter}`,
    },
  };

  const res = http.post('http://localhost:8000/api/generate', payload, params);
  check(res, {
    'accepted or ok': (r) => r.status === 200 || r.status === 202,
  });

  sleep(0.5);
}
