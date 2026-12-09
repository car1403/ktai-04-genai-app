const form = document.getElementById('note-form');
const status = document.getElementById('status');
const saveButton = document.getElementById('save-note');
// null이면 새 메모, ID가 있으면 그 메모를 수정합니다.
let editingId = null;

function clearForm() {
  editingId = null;
  form.reset();
  saveButton.textContent = '새 메모 저장';
}

async function loadNotes() {
  const notes = await apiRequest('GET', '/notes?limit=20');
  const list = document.getElementById('note-list');
  list.replaceChildren();
  document.getElementById('count').textContent = '조회한 메모: ' + notes.length + '건 (최대 20건)';
  for (const note of notes) {
    const article = document.createElement('article');
    const title = document.createElement('strong');
    title.textContent = note.title;
    const content = document.createElement('pre');
    content.textContent = note.content;
    const id = document.createElement('small');
    id.textContent = 'ID: ' + note.id;
    const editButton = document.createElement('button');
    editButton.textContent = '수정하기';
    editButton.addEventListener('click', () => {
      // DB 값이 입력창에 들어갑니다. 실제 수정 요청은 저장 버튼에서 보냅니다.
      editingId = note.id;
      document.getElementById('title').value = note.title;
      document.getElementById('content').value = note.content;
      saveButton.textContent = '이 메모 수정 저장';
      status.textContent = '수정할 내용을 입력하고 저장하세요.';
    });
    const deleteButton = document.createElement('button');
    deleteButton.textContent = '삭제';
    deleteButton.addEventListener('click', async () => {
      if (!window.confirm('이 메모 한 건을 삭제할까요?')) return;
      deleteButton.disabled = true;
      try {
        await apiRequest('DELETE', '/notes/' + note.id);
        if (editingId === note.id) clearForm();
        status.textContent = '삭제했습니다.';
        try { await loadNotes(); }
        catch (error) { status.textContent = '삭제 완료. 목록 갱신 실패: ' + error.message; }
      } catch (error) { status.textContent = '삭제 실패: ' + error.message; }
      finally { deleteButton.disabled = false; }
    });
    article.append(title, content, id, editButton, deleteButton);
    list.append(article);
  }
}

form.addEventListener('submit', async event => {
  event.preventDefault(); // 폼 제출로 화면 전체가 새로고침되는 것을 막습니다.
  const data = {title: document.getElementById('title').value,
                content: document.getElementById('content').value};
  saveButton.disabled = true;
  try {
    if (editingId === null) await apiRequest('POST', '/notes', data);
    else await apiRequest('PUT', '/notes/' + editingId, data);
    clearForm();
    status.textContent = '저장했습니다.';
    try { await loadNotes(); }
    catch (error) { status.textContent = '저장 완료. 목록 갱신 실패: ' + error.message; }
  } catch (error) { status.textContent = '저장 실패: ' + error.message; }
  finally { saveButton.disabled = false; }
});
document.getElementById('cancel-edit').addEventListener('click', () => {
  clearForm(); status.textContent = '새 메모 입력으로 돌아왔습니다.';
});
document.getElementById('refresh').addEventListener('click', () => {
  loadNotes().catch(error => { status.textContent = '조회 실패: ' + error.message; });
});
loadNotes().catch(error => { status.textContent = '조회 실패: ' + error.message; });
