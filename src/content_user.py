# 사용자 교육 (60분) 내용
import html
def ui(s): return f'<span class="ui">{s}</span>'
def note(t, b, warn=False): return f'<div class="note{" warn" if warn else ""}"><b>{t}</b>{b}</div>'
def P(t): return f'<div class="prompt"><button class="copy" type="button">복사</button><p>{html.escape(t)}</p></div>'

HERO = """
<div class="mock" role="img" aria-label="Gemini Enterprise 대화 화면 예시: 작업 전 안전 점검 질문과 출처가 달린 답변">
  <div class="rail"><div class="on">새 채팅</div><div>에이전트</div><div>Deep Research</div><div>Gemini Notebook</div><div>Skill</div><div>Project</div><div>Inbox</div></div>
  <div class="win">
    <div class="bub">2라인 분할기 반죽 걸림을 제거하려고 해. 작업 전에 확인할 순서를 사내 문서 기준으로 알려줘.</div>
    <div class="ans"><b>작업 전 확인 순서</b> (사내 문서 기준 요약)
      <ol><li>설비 정지 후 주 전원 차단·잠금·표지 부착(LOTO)<span class="cite">EHS 분할기 안전작업표준</span></li>
      <li>잔류 에너지(공압·회전부) 해소와 재기동 불가 확인<span class="cite">LOTO 절차서</span></li>
      <li>2인 1조, 보호구 착용 후 작업 시작 보고<span class="cite">위험성평가 결과</span></li></ol>
      <p class="advis">참고용 답변입니다. 작업 허가와 감독자 승인 절차를 대신하지 않습니다.</p></div>
    <div class="inp">Gemini에게 물어보기 <span>회사 데이터</span><span>Deep Research</span><span>Canvas</span></div>
  </div>
</div>
<p class="meta" style="margin-top:8px">예시 화면입니다. 문서 이름과 답변은 교육용으로 만든 것이며, 실제 답변은 연결된 회사 문서에 따라 달라집니다.</p>
"""

INTRO = """<div class="intro"><h2>이 과정의 결론</h2>
<p>Gemini Enterprise는 <b>내가 열 수 있는 회사 문서와 데이터만 근거로</b> 답합니다. 회사 Microsoft 계정으로 들어와서, 질문할 때 <b>어떤 자료를 근거로 할지</b>를 정하고, 반복되는 일은 <b>Skill·에이전트·Workflow</b>로 만들어 둡니다. 안전·품질 답변은 언제나 참고용이며 최종 판단은 사람이 합니다.</p></div>"""

CHAPTERS = [
{"no":1,"toc":"접속하고 내 환경 맞추기","title":"접속하고 내 환경 맞추기","time":"00:00","dur":8,
 "goal":"회사 Microsoft 계정(Entra ID)으로 Gemini Enterprise에 들어가고, 맞춤설정과 메모리를 켭니다.",
 "inthis":["로그인 흐름","오류가 나면","맞춤설정과 메모리"],
 "topics":[
  {"title":"회사 계정으로 로그인","short":"로그인","body":f"""
<ol>
<li>관리자가 공지한 Gemini Enterprise 링크를 <b>Chrome</b>에서 엽니다. 개인 Gmail이 로그인된 브라우저라면 회사용 Chrome 프로필을 따로 만듭니다.</li>
<li>Google 로그인 화면에 <b>회사 이메일</b>을 입력합니다.</li>
<li>자동으로 <b>Microsoft 로그인 화면</b>으로 넘어갑니다. 평소 쓰는 Microsoft 365 비밀번호와 MFA로 로그인합니다.</li>
<li>처음 한 번은 Google 서비스 약관 동의가 나옵니다. 동의하면 Gemini Enterprise 홈이 열립니다.</li>
</ol>
[[fig:u-login|전달받은 링크로 접속 후 회사 계정으로 로그인]]
{note("바로가기 만들기","Chrome 오른쪽 위 더보기 › 전송, 저장 및 공유 › ‘페이지를 앱으로 설치’를 누르면 작업 표시줄에 Gemini Enterprise 아이콘이 생깁니다.")}
"""},
  {"title":"오류 화면이 나오면","short":"오류","body":"""
<div class="scroll"><table class="stack"><thead><tr><th>화면</th><th>뜻</th><th>할 일</th></tr></thead><tbody>
<tr><td>403 (권한 부족)</td><td>사용 권한이 없거나 개인 Gmail로 접속함</td><td>회사 계정인지 확인, 맞다면 관리자에게 권한 요청</td></tr>
<tr><td>400 (라이선스 없음)</td><td>라이선스가 배정되지 않음</td><td>관리자에게 라이선스 배정 요청</td></tr>
<tr><td>Microsoft 로그인으로 안 넘어감</td><td>SSO 대상 그룹이 아님</td><td>파일럿 명단 포함 여부를 관리자에게 확인</td></tr>
</tbody></table></div>
[[fig:u-errors|권한이 없을 때와 라이선스가 없을 때의 오류 화면]]
"""},
  {"title":"맞춤설정과 메모리 켜기","short":"맞춤설정","body":f"""
<ol>
<li>왼쪽 아래 {ui("설정")} → {ui("맞춤설정")}</li>
<li>{ui("개인화")}에 이름, 직책, 업무(예: 청주센터 품질보증팀 VOC 담당)를 적습니다. 답변 수준과 예시가 내 업무에 맞춰집니다.</li>
<li>아래 {ui("메모리")}에서 Gemini가 기억해도 되는 데이터(메일·캘린더·Drive)에 {ui("승인")}을 누릅니다. 메일·Drive·캘린더의 ‘스마트 기능’이 켜져 있어야 동작합니다.</li>
</ol>
[[fig:u-personal|설정 › 맞춤설정]]
[[fig:u-memory|개인화 정보와 메모리 승인]]
"""},
 ],
 "sources":[("메가존소프트: Gemini Enterprise Free Trial Guide - User","https://drive.google.com/file/d/1lsVgexu-In3qL8MGBjql9FkE7GEAa1GC/view"),
            ("메가존소프트: 맞춤설정 및 메모리 활성화 가이드","https://drive.google.com/file/d/1QaMWI0uMjR9r1cr2_Myg5zoCZSvJzm1w/view")]},

{"no":2,"toc":"질문 잘하기: 도구·모델·자료 선택","title":"질문 잘하기: 도구·모델·자료 선택","time":"00:08","dur":12,
 "goal":"질문마다 알맞은 자료 범위와 도구를 골라, 출처가 달린 답을 받습니다.",
 "inthis":["입력창의 도구와 모델","회사 데이터와 웹 검색 구분","파일 올리기, 후속 질문, Canvas"],
 "topics":[
  {"title":"입력창 한 번에 보기","short":"도구와 모델","body":f"""
<ul>
<li>{ui("도구")}: 회사 데이터 검색, 웹 검색(Google), Canvas(문서·슬라이드 만들기), Deep Research, 이미지·동영상 만들기</li>
<li>{ui("모델")}: <b>Flash</b>는 빠른 일상 작업, <b>Pro</b>는 여러 자료를 비교·분석하는 복잡한 작업</li>
</ul>
[[fig:u-chat-tools|Gemini Enterprise 기본 화면: 질문, 도구, 모델]]
"""},
  {"title":"근거 자료 고르기","short":"자료 선택","body":f"""
<p>질문 전에 어떤 자료를 근거로 할지 고릅니다. 파일럿에서는 <b>EHS Knowledge</b>와 <b>Quality Knowledge</b> 공유 드라이브가 연결됩니다. 내가 원래 열 수 있는 문서만 답변에 쓰입니다.</p>
[[fig:u-datasource|질문에 쓸 데이터 소스 선택]]
<p>좋은 질문의 네 요소: <b>역할</b>(누구 입장에서) · <b>대상</b>(설비·제품·로트) · <b>근거</b>(어느 문서·기간) · <b>형식</b>(표, 체크리스트, 3줄 요약)</p>
{P("나는 시화센터 생산 라인리더야. EHS Knowledge 문서만 근거로, 스파이럴 쿨러 내부 청소 작업 전에 확인할 항목을 체크리스트 표(항목, 확인 방법, 근거 문서)로 만들어줘. 문서에 없는 내용은 ‘문서 없음’으로 표시해.")}
{P("Quality Knowledge에서 식빵류 곰팡이 관련 과거 VOC 조사 보고서를 찾아, 공통 원인과 재발 방지 조치를 표로 정리해줘. 보고서 이름을 함께 적어줘.")}
"""},
  {"title":"파일 올리기와 후속 질문","short":"파일·후속 질문","body":f"""
<p>{ui("+")}로 PDF·엑셀·이미지를 올려 바로 질문할 수 있습니다. 답변 일부를 드래그해 {ui("Gemini에게 물어보기")}를 누르면 그 부분만 더 깊게 묻습니다.</p>
[[fig:u-upload|파일 업로드]]
[[fig:u-followup|답변 일부를 선택해 후속 질문]]
"""},
  {"title":"Canvas로 문서 초안 만들기","short":"Canvas","body":f"""
<p>{ui("Canvas")}를 켜고 요청하면 대화 내용을 바탕으로 문서나 슬라이드 초안을 만들고, DOCX·PDF·PPTX로 내보낼 수 있습니다.</p>
[[fig:u-canvas|Canvas로 생성하고 내보내기]]
{P("방금 정리한 체크리스트를 바탕으로 신규 입사자용 1페이지 안전 교육 자료 초안을 Canvas로 만들어줘. 제목, 왜 중요한가, 작업 순서, 금지 행동 순서로.")}
"""},
  {"title":"이미지·동영상 만들기","short":"이미지·동영상","body":"""
<p>‘이미지를 만들어줘’ 또는 이미지 도구를 고르면 Nano Banana로, ‘동영상을 만들어줘’면 Veo로 만듭니다. 라이선스별 하루 생성량이 정해져 있고 초과분은 비용이 생길 수 있습니다.</p>
[[fig:u-image|이미지 생성]]
[[fig:u-veo|동영상 생성]]
"""},
 ],
 "lab":"<ol><li>위 첫 번째 프롬프트를 내 업무에 맞게 바꿔 질문합니다(설비·제품명 변경).</li><li>답변의 출처를 눌러 실제 문서와 내용이 맞는지 확인합니다.</li><li>같은 질문을 웹 검색만 켜고 다시 해 답이 어떻게 달라지는지 비교합니다.</li></ol>",
 "sources":[("Google Cloud: 어시스턴트 채팅(파일 형식·크기 제한)","https://docs.cloud.google.com/gemini/enterprise/docs/assistant-chat?hl=ko"),
            ("Google Cloud: Canvas","https://docs.cloud.google.com/gemini/enterprise/docs/assistant-canvas"),
            ("메가존소프트: Gemini Enterprise 사용자 가이드 v2 (화면 출처)","https://docs.google.com/presentation/d/11kS7VRSscZyT_GZkZEv_Ubnd7nkNaNayDd2rC2ImoIc/edit")]},

{"no":3,"toc":"Deep Research와 Gemini Notebook","title":"Google이 만든 에이전트: Deep Research와 Gemini Notebook","time":"00:20","dur":10,
 "goal":"넓게 조사할 때는 Deep Research, 정해진 문서만으로 공부·정리할 때는 Gemini Notebook을 고릅니다.",
 "inthis":["Deep Research 사용법","Gemini Notebook으로 문서 묶음 다루기","두 에이전트 고르는 법"],
 "topics":[
  {"title":"Deep Research: 조사 계획 → 보고서","short":"Deep Research","body":f"""
<p>요청하면 먼저 <b>조사 계획</b>을 보여 줍니다. 계획을 고치거나 승인하면 웹과 사내 자료를 모아 출처가 달린 보고서와 오디오 요약을 만듭니다.</p>
[[fig:u-deepresearch|Deep Research: 조사 계획, 세부정보, 최종 보고서, 오디오 요약]]
{P("2025~2026년 국내외 베이커리·식품 제조 현장의 끼임 사고 예방 사례와 관련 법규 변화를 조사해줘. 산업안전보건법, 중대재해처벌법 관련 내용과 제조 현장 적용 사례를 나눠서 정리해줘.")}
"""},
  {"title":"Gemini Notebook: 내가 넣은 자료만으로 답하기","short":"Gemini Notebook","body":f"""
<p>노트북에 넣은 자료만 근거로 답합니다. 인터넷 정보와 섞이지 않아야 하는 HACCP 계획, 제품 규격 같은 문서를 다룰 때 알맞습니다. 요약, FAQ, 마인드맵, 인포그래픽, 오디오 개요도 만들 수 있습니다.</p>
[[fig:u-notebook|Gemini Notebook이 할 수 있는 것]]
[[fig:u-notebook-where|Gemini Notebook 위치]]
[[fig:u-notebook-share|노트북 공유: 편집자·뷰어 권한]]
{P("이 노트북의 HACCP 계획서만 근거로, 신규 QA 담당자가 첫 주에 알아야 할 CCP 10개를 한계 기준과 모니터링 방법 중심으로 FAQ 형식으로 만들어줘.")}
"""},
  {"title":"어떤 걸 쓸까","short":"선택 기준","body":"""
<div class="scroll"><table class="stack"><thead><tr><th>상황</th><th>추천</th></tr></thead><tbody>
<tr><td>시장·법규·사례를 넓게 조사</td><td>Deep Research</td></tr>
<tr><td>정해진 문서 묶음을 깊게 이해·교육 자료화</td><td>Gemini Notebook</td></tr>
<tr><td>사내 문서에서 빨리 답 찾기</td><td>일반 채팅 + 회사 데이터</td></tr>
</tbody></table></div>
"""},
 ],
 "sources":[("Google Cloud: Deep Research","https://docs.cloud.google.com/gemini/enterprise/docs/research-assistant"),
            ("Google Cloud: Gemini Notebook Enterprise 개요","https://docs.cloud.google.com/gemini/enterprise/notebooklm-enterprise/docs/overview")]},

{"no":4,"toc":"Skill과 Project","title":"반복 업무는 Skill, 팀 자료는 Project","time":"00:30","dur":8,
 "goal":"같은 형식으로 반복하는 일은 Skill로, 팀이 함께 쓰는 자료와 대화는 Project로 묶습니다.",
 "inthis":["Skill 만들고 부르기","Skill 공유","Project 만들기"],
 "topics":[
  {"title":"Skill: /이름으로 부르는 업무 양식","short":"Skill","body":f"""
<p>Skill은 이름·설명·안내(지침) 세 칸으로 된 업무 양식입니다. 새 채팅에서 <code>/</code>를 입력하면 목록이 뜨고, 답변 위에 ‘사용된 Skill’이 표시됩니다. {ui("+ › Gemini로 Skill 만들기")}에 한 문장으로 설명하면 지침까지 자동으로 채워집니다.</p>
[[fig:u-skill|Skill이란]]
[[fig:u-skill-parts|Skill 구성요소: 이름, 설명, 안내]]
[[fig:u-skill-auto|Gemini로 Skill 자동 생성]]
<p>SPC 예시: 아차사고 자유 서술을 사내 양식으로 바꾸는 Skill</p>
{P("현장 작업자가 말로 적은 아차사고 내용을 붙여넣으면 위치, 설비, 위험 유형, 추정 원인, 즉시 조치, 추가 확인 필요 항목으로 나눠 표로 정리하는 Skill을 만들어줘. 원문에 없는 내용은 ‘확인 필요’로 적고 추측하지 않는다. 이름은 near-miss-form.")}
"""},
  {"title":"Skill 공유","short":"Skill 공유","body":"""
<p>Skill 상세 화면의 공유에서 사용자나 그룹을 추가합니다. 에이전트 안에서 Skill을 쓰는 경우 에이전트와 Skill을 각각 공유해야 합니다.</p>
[[fig:u-skill-share|Skill 공유하기]]
"""},
  {"title":"Project: 팀 자료와 대화를 한 공간에","short":"Project","body":"""
<p>Project는 설명·지식(파일, Drive, 메모)·팀원·채팅을 하나로 묶습니다. Project 안의 새 채팅은 설명과 지식을 기본 맥락으로 씁니다. 다른 채팅의 대화 내용은 공유되지 않으니, 계속 쓸 기준 자료는 <b>지식</b>에 넣습니다.</p>
[[fig:u-project|Project 소개]]
[[fig:u-project-new|새 Project 만들기]]
<p>예: ‘청주센터 VOC 개선 TF’ Project에 품질 기준서와 월별 VOC 요약을 지식으로 넣고, 설명에 “소비자 개인정보는 입력하지 않는다” 규칙을 적습니다.</p>
"""},
 ],
 "sources":[("메가존소프트: Gemini Enterprise 사용자 가이드 v2 – Skill, Project","https://docs.google.com/presentation/d/11kS7VRSscZyT_GZkZEv_Ubnd7nkNaNayDd2rC2ImoIc/edit")]},

{"no":5,"toc":"Agent Designer로 나만의 에이전트","title":"Agent Designer로 나만의 에이전트 만들기","time":"00:38","dur":10,
 "goal":"코딩 없이 역할·지침·지식을 가진 에이전트를 만들고 팀과 공유합니다.",
 "inthis":["에이전트 만들기 화면","SPC 예시: VOC 응대문 초안 도우미","공유하기"],
 "topics":[
  {"title":"에이전트 만들기","short":"만들기","body":f"""
<ol>
<li>왼쪽 {ui("에이전트")} → {ui("+ 새 에이전트")} → 자연어로 원하는 에이전트를 설명하거나 직접 설정</li>
<li>이름·설명·지침, 모델, 지식(파일·데이터 스토어), 대화 시작 문구, 일정(주기 실행)을 지정</li>
<li>오른쪽 미리보기에서 시험한 뒤 저장</li>
</ol>
[[fig:u-ad-open|Agent Designer 들어가기]]
[[fig:u-ad-make|자연어 또는 플로우 빌더로 만들기]]
[[fig:u-ad-config|일정, 모델, 맞춤설정, 지식 설정]]
"""},
  {"title":"SPC 예시: VOC 응대문 초안 도우미","short":"VOC 예시","body":f"""
<p>파일럿의 Agent 2(품질 VOC 조사·응대 도우미)를 축소한 연습입니다.</p>
<div class="scroll"><table class="stack"><thead><tr><th>항목</th><th>입력 예</th></tr></thead><tbody>
<tr><td>이름</td><td>VOC 응대문 초안 도우미</td></tr>
<tr><td>설명</td><td>VOC 요약을 받아 조사 체크리스트와 고객 응대문 초안을 만든다</td></tr>
<tr><td>지식</td><td>Quality Knowledge(응대 템플릿, 품질 기준)</td></tr>
<tr><td>대화 시작 문구</td><td>제품명, 소비기한 또는 로트, 불만 유형을 알려주세요.</td></tr>
</tbody></table></div>
{P("당신은 SPC삼립 품질보증팀의 VOC 담당자를 돕습니다. 사용자가 제품명, 소비기한(로트), 불만 유형(이물, 곰팡이, 맛 이상, 포장 불량)을 주면 1) 확인할 조사 항목 체크리스트, 2) 가능성이 높은 원인 가설과 근거 문서, 3) 사내 응대 템플릿 형식의 고객 응대문 초안을 순서대로 작성합니다. 원인을 단정하지 말고, 모든 초안 위에 ‘QA 검토 전 초안’이라고 표시합니다. 소비자 이름·연락처·주소는 요청하지도 기록하지도 않습니다.")}
"""},
  {"title":"에이전트 공유","short":"공유","body":"""
<p>만든 에이전트는 같은 Gemini Enterprise 앱 사용자에게 공유할 수 있습니다. 공유받은 사람은 에이전트 목록에서 바로 씁니다. 관리자가 정한 범위(예: QA 그룹)를 넘겨 공유하지 않습니다.</p>
[[fig:u-ad-share|에이전트 공유하기]]
"""},
 ],
 "lab":"<ol><li>위 지침으로 ‘VOC 응대문 초안 도우미’를 만듭니다.</li><li>가상의 VOC(예: “식빵, 소비기한 12/20, 곰팡이 의심”)로 시험합니다. 실제 소비자 정보는 넣지 않습니다.</li><li>답변이 단정하지 않는지, 근거 문서를 표시하는지 확인하고 지침을 한 줄 고쳐 다시 시험합니다.</li></ol>",
 "sources":[("Google Cloud: Agent Designer로 에이전트 만들기","https://docs.cloud.google.com/gemini/enterprise/docs/agent-designer/create-agent?hl=ko")]},

{"no":6,"toc":"Workflow와 Inbox","title":"Workflow와 Inbox: 사람 승인까지 자동화","time":"00:48","dur":7,
 "goal":"정해진 순서와 승인이 필요한 일을 Workflow로 만들고, 내 승인 요청은 Inbox에서 처리합니다.",
 "inthis":["Workflow 구조","프롬프트로 만들기와 테스트","Inbox에서 승인·반려"],
 "topics":[
  {"title":"Workflow: 트리거 + 단계 + 사람 승인","short":"Workflow","body":f"""
<p>트리거(수동·일정·앱 이벤트)와 단계(Gemini Agent, 흐름 제어, 사람 승인, 기존 에이전트)를 캔버스에 연결합니다. 승인 단계에서 실행이 멈추고 Inbox에 항목이 생깁니다.</p>
[[fig:u-wf|Workflow 기능]]
[[fig:u-wf-prompt|프롬프트로 Workflow 만들기]]
{P("‘아차사고 보고 검토’ Workflow를 만들어 줘. 실행할 때 위치, 설비, 내용을 입력받아. 1단계에서 사내 양식(위치, 설비, 위험 유형, 추정 원인, 즉시 조치)으로 정리하고, 2단계에서 EHS 담당자 승인을 받아. 승인되면 최종 보고서를 정리하고, 반려되면 의견을 받아 다시 정리해.")}
[[fig:u-wf-test|테스트 실행 중 승인 카드]]
{note("테스트도 실제로 동작합니다","Workflow에 메일·Drive 같은 앱을 연결하면 테스트 실행에서도 메일이 실제로 발송되고 파일이 바뀝니다. 파일럿에서는 수신자를 본인으로 두고 시험하세요.", True)}
"""},
  {"title":"Inbox: 나에게 온 승인 요청","short":"Inbox","body":"""
<p>Inbox의 ‘입력 필요’ 탭에 내 차례인 일이 모입니다. 항목을 열어 이전 단계 결과를 보고, 댓글과 함께 승인 또는 거부합니다. 알림 배지가 없으니 하루 몇 번 직접 확인합니다.</p>
[[fig:u-inbox|Inbox 소개]]
[[fig:u-inbox-approve|승인 카드: 댓글과 함께 결정]]
"""},
 ],
 "sources":[("메가존소프트: Gemini Enterprise 사용자 가이드 v2 – Workflow, Inbox","https://docs.google.com/presentation/d/11kS7VRSscZyT_GZkZEv_Ubnd7nkNaNayDd2rC2ImoIc/edit")]},

{"no":7,"toc":"안전한 사용 수칙·Q&A","title":"안전한 사용 수칙과 Q&A","time":"00:55","dur":5,
 "goal":"파일럿 기간 동안 지켜야 할 규칙을 확인합니다.",
 "inthis":["다섯 가지 수칙","도움 받는 곳"],
 "topics":[
  {"title":"다섯 가지 수칙","short":"수칙","body":"""
<ol>
<li><b>안전 답변은 참고용</b>: 작업 허가, LOTO, 감독자 승인 같은 법정·사내 절차를 대신하지 않습니다. 체크리스트에 빠진 항목이 보이면 바로 EHS 담당자에게 알립니다.</li>
<li><b>출처 확인</b>: HACCP·규격 관련 답변은 출처 문서가 승인된 최신 버전인지 확인합니다.</li>
<li><b>개인정보 입력 금지</b>: 소비자 이름·연락처·주소는 입력하지 않습니다(VOC 데이터는 비식별 상태로만 사용).</li>
<li><b>영업비밀 입력 금지</b>: 제품 배합(레시피) 정보는 파일럿 범위에서 제외됩니다.</li>
<li><b>사람이 최종 검토</b>: 고객에게 나가는 문장, 보고서 초안은 담당자가 읽고 고친 뒤 사용합니다.</li>
</ol>
"""},
  {"title":"도움 받는 곳","short":"도움","body":"""
<ul><li>접속·권한·라이선스: 사내 GE 관리자(DX/IT AI 챔피언)</li><li>UAT 기간 질문: 매일 운영되는 오피스아워(최대 30분)</li><li>피드백: 잘 된 질문과 틀린 답변은 화면 캡처와 함께 AI 챔피언에게 전달하면 골든 데이터셋 평가에 반영됩니다.</li></ul>
"""},
 ],
 "sources":[("SPC삼립 Gemini Enterprise Pilot SOW – 보안·업계 요구사항","https://docs.google.com/document/d/1wlDXgu8i1104LJh5ID-tn7EawGuXhzIYUcLKlEkTL2A/edit")]},
]

# ── B안(WIF) 반영 ──
_t = CHAPTERS[0]["topics"][0]
_t["title"] = "회사 계정으로 로그인"
_t["body"] = f"""
<p>회사가 고른 인증 방식에 따라 로그인 화면 순서가 조금 다릅니다. 둘 다 <b>평소 쓰는 Microsoft 365 계정과 MFA</b>로 들어갑니다.</p>
<div class="two">
<div class="card"><h4>A안 (Google ID)</h4><ol><li>공지된 링크를 Chrome에서 열기</li><li>Google 로그인 화면에 회사 이메일 입력</li><li>Microsoft 로그인 화면으로 넘어가면 비밀번호·MFA</li><li>처음 한 번 Google 서비스 약관 동의</li></ol></div>
<div class="card"><h4>B안 (WIF)</h4><ol><li>공지된 링크(auth.cloud.google로 시작)를 열기</li><li>바로 Microsoft 계정 선택·로그인 화면</li><li>비밀번호·MFA 후 Gemini Enterprise 홈</li><li>주소창은 vertexaisearch.cloud.google로 바뀜</li></ol></div>
</div>
[[fig:u-login|A안: 전달받은 링크로 접속 후 회사 계정으로 로그인]]
[[fig:w-login|B안: 링크를 열면 Microsoft 계정 선택 화면이 바로 나옴]]
{note("개인 계정과 섞이지 않게","개인 Gmail이나 다른 회사 Microsoft 계정이 로그인된 브라우저라면 회사용 Chrome 프로필을 따로 만드세요. Chrome 더보기 › 전송, 저장 및 공유 › ‘페이지를 앱으로 설치’로 작업 표시줄 아이콘도 만들 수 있습니다.")}
"""
CHAPTERS[0]["topics"][2]["body"] = CHAPTERS[0]["topics"][2]["body"].replace(
 "메일·Drive·캘린더의 ‘스마트 기능’이 켜져 있어야 동작합니다.</li>",
 "메일·Drive·캘린더의 ‘스마트 기능’이 켜져 있어야 동작합니다(A안, Google Workspace 사용 시).</li>")
CHAPTERS[1]["topics"][1]["body"] = CHAPTERS[1]["topics"][1]["body"].replace(
 "[[fig:u-datasource|질문에 쓸 데이터 소스 선택]]",
 """[[fig:u-datasource|질문에 쓸 데이터 소스 선택]]
<p><b>SharePoint를 연결한 경우</b>: 처음 한 번은 데이터 소스 목록에서 SharePoint 옆 <span class="ui">승인</span>을 누르고 Microsoft 계정으로 로그인해야 검색됩니다. 내가 SharePoint에서 열 수 있는 문서만 답변에 쓰입니다.</p>
[[fig:s-user-auth|SharePoint 최초 승인]]""").replace(
 "파일럿에서는 <b>EHS Knowledge</b>와 <b>Quality Knowledge</b> 공유 드라이브가 연결됩니다.",
 "파일럿에서는 <b>EHS Knowledge</b>와 <b>Quality Knowledge</b> 자료(Google Drive 공유 드라이브 또는 SharePoint 사이트)가 연결됩니다.")
