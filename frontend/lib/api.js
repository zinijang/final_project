// 백엔드 호출은 여기서만. 화면 코드는 api.get('/api/...') 처럼 쓰세요.
const BASE = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

export const api = {
  get: async (path) => (await fetch(BASE + path, { cache: 'no-store' })).json(),
  post: async (path, body) =>
    (await fetch(BASE + path, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) })).json(),
};
