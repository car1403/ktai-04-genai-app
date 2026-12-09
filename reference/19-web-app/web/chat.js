const form = document.getElementById('chat-form');
const status = document.getElementById('status');
const answer = document.getElementById('answer');
const sendButton = document.getElementById('send');
const retryButton = document.getElementById('retry');
let currentRecord = null;

form.addEventListener('submit', async event => {
  event.preventDefault();
  const data = {
    question: document.getElementById('question').value,
    evidence: document.getElementById('evidence').value,
    category: document.getElementById('category').value,
    provider: document.getElementById('provider').value,
    save: document.getElementById('save').checked
  };
  // 19단원에만 이 체크박스가 있습니다. 18단원 요청에는 필드를 넣지 않습니다.
  const fewShot = document.getElementById('few-shot');
  if (fewShot !== null) data.few_shot = fewShot.checked;
  sendButton.disabled = true;
  currentRecord = null;
  retryButton.hidden = true;
  answer.textContent = '';
  status.textContent = '실제 모델의 답변을 기다리는 중입니다.';
  try {
    const result = await apiRequest('POST', '/api/answer', data);
    currentRecord = result.record;
    answer.textContent = result.record.answer;
    status.textContent = result.saved ? '답변과 대화를 저장했습니다.' : '답변을 받았습니다. 저장은 선택하지 않았습니다.';
    if (result.storage_error) {
      status.textContent = '답변은 받았지만 저장 실패: ' + result.storage_error;
      retryButton.hidden = false;
    }
    if (result.few_shot && result.few_shot.requested) {
      status.textContent += ' 사용한 과거 예제: ' + result.few_shot.used_count + '건.';
    }
  } catch (error) { status.textContent = '요청 실패: ' + error.message; }
  finally { sendButton.disabled = false; }
});

retryButton.addEventListener('click', async () => {
  if (currentRecord === null) return;
  retryButton.disabled = true;
  try {
    // 기존 답변을 같은 ID로 저장합니다. 모델을 다시 호출하지 않습니다.
    await apiRequest('POST', '/api/logs', currentRecord);
    retryButton.hidden = true;
    status.textContent = '같은 대화를 저장했습니다. 모델은 다시 호출하지 않았습니다.';
  } catch (error) { status.textContent = '저장 재시도 실패: ' + error.message; }
  finally { retryButton.disabled = false; }
});
