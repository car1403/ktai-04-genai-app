// HTML → JavaScript → 서버 API → JSON 응답 순서로 읽습니다.
// method: GET·POST·PUT·DELETE / path: 서버 주소 / data: 보낼 객체
async function apiRequest(method, path, data) {
  const options = {method: method};
  if (data !== undefined) {
    options.headers = {'Content-Type': 'application/json'};
    // JavaScript 객체를 서버에 보낼 JSON 문자열로 바꿉니다.
    options.body = JSON.stringify(data);
  }
  const response = await fetch(path, options);
  const result = await response.json();
  if (!response.ok) {
    // 422 입력 오류의 detail은 배열일 수 있어 문자열로 바꿉니다.
    const message = typeof result.detail === 'string'
      ? result.detail : JSON.stringify(result.detail || result);
    throw new Error(message);
  }
  return result;
}
