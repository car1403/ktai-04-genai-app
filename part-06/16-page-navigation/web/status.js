// a 링크는 화면 이동, fetch는 데이터를 요청하는 역할입니다.
const checkButton = document.getElementById('check');
checkButton.addEventListener('click', async () => {
  const status = document.getElementById('status');
  checkButton.disabled = true;
  status.textContent = '서버에 요청 중입니다.';
  try {
    const result = await apiRequest('GET', '/health');
    status.textContent = '서버 상태: ' + result.status;
  } catch (error) {
    status.textContent = '연결 실패: ' + error.message;
  } finally {
    checkButton.disabled = false;
  }
});
