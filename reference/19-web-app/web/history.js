const status = document.getElementById('status');
const refreshButton = document.getElementById('refresh');

async function loadHistory() {
  const records = await apiRequest('GET', '/api/logs?limit=10');
  const list = document.getElementById('history-list');
  list.replaceChildren();
  status.textContent = records.length ? '최근 대화 ' + records.length + '건' : '저장된 대화가 없습니다. 질문 화면에서 저장을 선택하세요.';
  for (const record of records) {
    const article = document.createElement('article');
    const title = document.createElement('strong');
    title.textContent = record.category + ' / ' + record.provider;
    const content = document.createElement('pre');
    // 사용자·모델의 문자열은 HTML 코드로 해석하지 않고 글자로 표시합니다.
    content.textContent = '질문: ' + record.question + '\n답변: ' + (record.answer || '답변 없음');
    const id = document.createElement('small');
    id.textContent = '상담 ID: ' + record.id;
    article.append(title, content, id);
    const selection = document.getElementById('example-category');
    if (selection !== null && record.status === 'answered') {
      const label = document.createElement('p');
      label.textContent = record.helpful === true ? '예제로 선택됨' : '예제로 선택하지 않음';
      const selectButton = document.createElement('button');
      const clearButton = document.createElement('button');
      selectButton.textContent = '예제로 선택';
      clearButton.textContent = '선택 해제';
      async function changeSelection(helpful) {
        selectButton.disabled = true; clearButton.disabled = true;
        try {
          await apiRequest('POST', '/api/feedback', {record_id: record.id, helpful: helpful});
          label.textContent = helpful ? '예제로 선택됨' : '예제로 선택하지 않음';
          status.textContent = '예제 선택을 저장했습니다. 다음 질문에 사용하려면 유형도 맞춰 주세요.';
        } catch (error) { status.textContent = '선택 저장 실패: ' + error.message; }
        finally { selectButton.disabled = false; clearButton.disabled = false; }
      }
      selectButton.addEventListener('click', () => changeSelection(true));
      clearButton.addEventListener('click', () => changeSelection(false));
      article.append(label, selectButton, clearButton);
    }
    list.append(article);
  }
}
refreshButton.addEventListener('click', async () => {
  refreshButton.disabled = true;
  try { await loadHistory(); }
  catch (error) { status.textContent = '조회 실패: ' + error.message; }
  finally { refreshButton.disabled = false; }
});
loadHistory().catch(error => { status.textContent = '조회 실패: ' + error.message; });

// 19단원: 선택한 유형의 실제 예제를 모델 호출 없이 확인합니다.
const exampleButton = document.getElementById('check-examples');
if (exampleButton !== null) {
  exampleButton.addEventListener('click', async () => {
    exampleButton.disabled = true;
    const output = document.getElementById('examples');
    try {
      const category = document.getElementById('example-category').value;
      const examples = await apiRequest('GET', '/api/examples?category=' + encodeURIComponent(category));
      output.textContent = '예제 ' + examples.length + '건\n' + JSON.stringify(examples, null, 2);
    } catch (error) { output.textContent = '예제 조회 실패: ' + error.message; }
    finally { exampleButton.disabled = false; }
  });
}
