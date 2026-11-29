# 관리자 교육 (90분) 내용
def ui(s): return f'<span class="ui">{s}</span>'
def note(t, b, warn=False): return f'<div class="note{" warn" if warn else ""}"><b>{t}</b>{b}</div>'

HERO = """
<div class="flow" role="img" aria-label="Entra ID에서 Google Workspace와 Google Cloud를 거쳐 Gemini Enterprise로 이어지는 계정 연결 구조">
  <div class="node ms"><span class="tag">원본</span><h3>Microsoft Entra ID</h3><p>사용자·그룹의 유일한 원본. 입사·퇴사·부서 이동은 여기서만 처리합니다.</p></div>
  <div class="arrow">SCIM 자동 프로비저닝<b></b>약 40분 주기</div>
  <div class="node"><span class="tag">Google 계정</span><h3>Google Workspace<br>(Cloud Identity)</h3><p>Entra 사용자·그룹이 같은 이메일로 복제됩니다. Drive 공유 드라이브 권한도 이 계정 기준입니다.</p></div>
  <div class="arrow">IAM 역할 · 라이선스<b></b>그룹 단위 부여</div>
  <div class="node ge"><span class="tag">서비스</span><h3>GCP 프로젝트<br>Gemini Enterprise</h3><p>ID 공급자는 Google ID. 파일럿 그룹에만 역할과 라이선스를 줍니다.</p></div>
  <div class="sso"><em>로그인(SAML SSO)</em><span>사용자가 회사 이메일 입력</span>→<span>Google이 Entra ID로 인증을 넘김</span>→<span>Entra 로그인·MFA</span>→<span>Gemini Enterprise 접속</span></div>
  <div class="data">연결 데이터: Google Drive 공유 드라이브(EHS Knowledge, Quality Knowledge) · BigQuery 파일럿 데이터셋</div>
</div>
"""

INTRO = """<div class="intro"><h2>이 과정의 결론</h2>
<p>SPC삼립 파일럿은 <b>Entra ID를 원본으로 두고, SCIM으로 Google Workspace에 계정을 복제하고, 로그인은 SAML로 Entra에 맡기는 방식</b>으로 구성합니다. Gemini Enterprise의 ID 공급자는 <b>Google ID</b>를 선택합니다. 파일럿 데이터가 Google Drive 공유 드라이브에 있고, Google 문서상 Google Workspace 데이터 소스는 Google ID로만 연결되기 때문입니다.</p>
<p>교육 순서는 실제 작업 순서와 같습니다. 1~2장은 Entra ID와 Google 관리 콘솔, 3장은 Google Cloud, 4~5장은 Gemini Enterprise 콘솔에서 진행합니다.</p></div>"""

CHAPTERS = [
{"no":0,"toc":"구성 개요와 사전 준비","title":"구성 개요와 사전 준비","time":"00:00","dur":10,
 "goal":"파일럿 범위와 계정 연결 구조를 이해하고, 작업 전에 필요한 권한과 정보를 확인합니다.",
 "inthis":["파일럿 범위(사용자·데이터·에이전트)","왜 SCIM + SSO + Google ID인가","역할 분담과 사전 점검표"],
 "topics":[
  {"title":"SPC삼립 파일럿 한눈에 보기","short":"파일럿 범위","body":f"""
<p>SOW 기준 파일럿은 2026년 12월 1일부터 18일까지 3주간, 시화·청주 생산센터를 중심으로 최대 50명이 실제 업무 데이터로 진행합니다.</p>
<div class="scroll"><table class="stack"><thead><tr><th>구분</th><th>내용</th></tr></thead><tbody>
<tr><td>사용자(최대 50명)</td><td>생산 약 18명 · 설비보전/EHS 약 12명 · 품질(QA/VOC) 약 15명 · AI 챔피언(DX/IT) 약 5명</td></tr>
<tr><td>데이터</td><td>Google Drive 공유 드라이브 2개(EHS Knowledge, Quality Knowledge), BigQuery 파일럿 데이터셋(설비 마스터, 아차사고·사고 이력, 비식별 VOC, 로트·CCP 기록)</td></tr>
<tr><td>에이전트</td><td>Agent 1 라인 안전 작업 전 점검·아차사고 보고(ADK), Agent 2 품질 VOC 조사·응대 도우미(Agent Designer)</td></tr>
<tr><td>일정</td><td>1주차 착수·설계 → 2주차 인증·커넥터·에이전트 구성 → 3주차 UAT·사용자 교육·종료 보고</td></tr>
</tbody></table></div>
{note("이 교육의 범위","관리자 교육은 2주차 ‘인증 설정(Milestone 2)’과 ‘콘솔 설정’을 고객사 관리자가 직접 운영할 수 있게 하는 것이 목적입니다. 에이전트 개발(ADK)은 다루지 않습니다.")}
"""},
  {"title":"왜 ‘SCIM + SAML SSO + Google ID’ 조합인가","short":"인증 방식 선택","body":f"""
<p>Entra ID 사용자가 Gemini Enterprise를 쓰는 방법은 두 가지입니다.</p>
<div class="two">
<div class="card"><h4>A. Google 계정으로 동기화 (이번 과정)</h4><ul><li>Entra → Google Workspace로 사용자·그룹을 SCIM 복제</li><li>로그인은 SAML로 Entra에 위임 → 비밀번호·MFA는 Entra 그대로</li><li>Gemini Enterprise ID 공급자: <b>Google ID</b></li><li>Google Drive·Gmail·캘린더 등 Workspace 데이터 연결 가능</li></ul></div>
<div class="card"><h4>B. Workforce Identity Federation (부록 A)</h4><ul><li>Google 계정을 만들지 않고 Entra 토큰으로 바로 로그인</li><li>Gemini Enterprise ID 공급자: <b>서드 파티 ID</b></li><li>Microsoft 365 데이터를 수집(ingestion) 방식으로 연결할 때 필요</li><li>Google Workspace 데이터 소스는 연결 불가</li></ul></div>
</div>
<p>SPC삼립 파일럿의 지식 자료는 Google Drive 공유 드라이브에 있으므로 A안이 맞습니다. Google 공식 문서도 Google ID를 권장 ID 공급자로 두고, Google Workspace 데이터 소스에는 Google ID가 필수라고 안내합니다.</p>
{note("한 위치에 ID 공급자는 하나","Gemini Enterprise는 위치(global, us, eu)마다 ID 공급자 유형을 하나만 고릅니다. 나중에 바꾸면 데이터 스토어를 다시 만들어야 하고 사용자 ID가 바뀌어 기존 대화 기록을 찾을 수 없습니다. 처음에 정하고 시작하세요.", True)}
"""},
  {"title":"역할 분담과 사전 점검표","short":"사전 점검","body":"""
<div class="scroll"><table class="stack"><thead><tr><th>담당</th><th>필요 권한</th><th>이 과정에서 하는 일</th></tr></thead><tbody>
<tr><td>Entra ID 관리자</td><td>클라우드 애플리케이션 관리자 이상(앱 소유자 가능)</td><td>엔터프라이즈 앱 2개 생성, 프로비저닝·SSO 설정, 파일럿 그룹 관리</td></tr>
<tr><td>Google Workspace 관리자</td><td>최고 관리자</td><td>프로비저닝 전용 계정·OU, 도메인 확인, SSO 프로필</td></tr>
<tr><td>GCP 조직/프로젝트 관리자</td><td>조직 관리자, 프로젝트 소유자</td><td>프로젝트·API·결제 연결, IAM 역할 부여</td></tr>
<tr><td>Gemini Enterprise 관리자</td><td>Gemini Enterprise 관리자, 서비스 사용량 소비자</td><td>앱 생성, 라이선스, 데이터 스토어, 기능·보안 설정</td></tr>
</tbody></table></div>
<p><b>작업 전에 확인할 것</b></p>
<ol>
<li>Entra 사용자의 UPN 또는 메일 주소 도메인이 Google Workspace에 등록·확인된 도메인과 같은지(예: 회사 메일 도메인)</li>
<li>파일럿 사용자 명단 50명과 코호트별 Entra 보안 그룹(아래 예시 이름 사용 권장)</li>
<li>Gemini Enterprise 라이선스(또는 체험판)와 결제 계정</li>
<li>EHS Knowledge·Quality Knowledge 공유 드라이브의 공유 설정이 실제 권한과 맞는지</li>
</ol>
<div class="scroll"><table><thead><tr><th>예시 그룹(Entra 보안 그룹 → Google 그룹)</th><th>용도</th></tr></thead><tbody>
<tr><td><code>ge-pilot-all</code></td><td>파일럿 전체 50명: SSO 대상, Gemini Enterprise 사용자 역할</td></tr>
<tr><td><code>ge-pilot-production</code> · <code>ge-pilot-ehs</code></td><td>Agent 1 공유 대상</td></tr>
<tr><td><code>ge-pilot-qa</code></td><td>Agent 2 공유 대상</td></tr>
<tr><td><code>ge-pilot-dx</code></td><td>AI 챔피언, 에이전트 제작 권한</td></tr>
</tbody></table></div>
"""},
 ],
 "sources":[("Google Cloud: Gemini Enterprise 아이덴티티 공급자 구성","https://docs.cloud.google.com/gemini/enterprise/docs/configure-identity-provider"),
            ("Google Cloud: 외부 IdP 페더레이션 아키텍처 비교","https://docs.cloud.google.com/iam/docs/federated-identity-architectures"),
            ("SPC삼립 Gemini Enterprise Pilot SOW (Google Drive)","https://docs.google.com/document/d/1wlDXgu8i1104LJh5ID-tn7EawGuXhzIYUcLKlEkTL2A/edit")]},

{"no":1,"path":"A","toc":"Entra ID → Google Workspace 계정 동기화","title":"Entra ID 사용자·그룹을 Google Workspace에 등록하기 (SCIM)","time":"00:10","dur":20,
 "goal":"Entra ID의 파일럿 사용자와 그룹이 Google Workspace(Cloud Identity)에 자동으로 만들어지고 유지되게 합니다.",
 "inthis":["Google 쪽 프로비저닝 전용 계정 준비","Entra 엔터프라이즈 앱으로 자동 프로비저닝 켜기","범위 지정과 결과 확인"],
 "topics":[
  {"title":"Google 쪽 준비: 프로비저닝 전용 계정","short":"Google 쪽 준비","body":f"""
<p>Entra ID는 Google 관리자 계정 하나의 권한으로 Google Directory API를 호출해 사용자를 만듭니다. 사람 관리자 계정 대신 <b>전용 계정</b>을 따로 둡니다.</p>
<ol>
<li><a href="https://admin.google.com" target="_blank" rel="noopener">admin.google.com</a>에 최고 관리자로 로그인 → {ui("디렉터리 › 조직 단위")} → 조직 단위 <code>Automation</code> 생성</li>
<li>{ui("사용자 추가")}: 이름 <code>Microsoft Entra ID</code> / 성 <code>Provisioning</code> / 기본 이메일 <code>azuread-provisioning@회사도메인</code>, 조직 단위 <code>Automation</code>. 비밀번호 직접 입력(다음 로그인 시 변경 요구 해제)</li>
<li>권한 부여: {ui("계정 › 관리자 역할")}에서 다음 중 하나를 선택
 <ul><li><b>최고 관리자</b>: 모든 사용자 관리 가능(가이드 화면 방식)</li>
 <li><b>위임 관리자(권장)</b>: 새 역할 <code>Microsoft Entra ID</code> 생성 → Admin API 권한 {ui("조직 단위 › 읽기")}, {ui("사용자")}, {ui("그룹")} 사용 설정 → 전용 계정에 할당. 일반 사용자만 관리하므로 사고 범위가 작습니다.</li></ul></li>
<li>{ui("계정 › 도메인 › 도메인 관리")}에서 Entra UPN·메일에 쓰는 도메인이 모두 확인 상태인지 점검</li>
</ol>
[[fig:a-gws-superadmin|Google 관리 콘솔 › 관리자 역할에서 전용 계정에 관리자 권한을 부여하는 화면]]
{note("2단계 인증","전용 계정은 사람이 로그인하지 않지만 강한 권한을 가집니다. 2단계 인증을 켜 두고 비밀번호는 보안 금고에 보관하세요.")}
"""},
  {"title":"Entra ID에 프로비저닝용 엔터프라이즈 앱 만들기","short":"엔터프라이즈 앱 생성","body":f"""
<ol>
<li><a href="https://entra.microsoft.com" target="_blank" rel="noopener">entra.microsoft.com</a> → {ui("Entra ID › 엔터프라이즈 앱")} → {ui("새 애플리케이션")}</li>
<li>검색창에 <code>Google Cloud</code> 입력 → <b>Google Cloud / G Suite Connector by Microsoft</b> 선택</li>
<li>이름을 <code>Google Cloud (Provisioning)</code>으로 바꿔 {ui("만들기")}. SSO용 앱은 2장에서 따로 하나 더 만듭니다(용도 분리).</li>
<li>{ui("관리 › 속성")}: 사용자 로그인 사용 <b>아니요</b>, 할당 필요 <b>아니요</b>, 사용자에게 표시 <b>아니요</b> → 저장</li>
</ol>
[[fig:a-entra-newapp|엔터프라이즈 앱 › 새 애플리케이션]]
[[fig:a-entra-gallery|갤러리에서 Google Cloud / G Suite Connector by Microsoft 검색]]
[[fig:a-entra-create|앱 이름 지정 후 만들기]]
"""},
  {"title":"자동 프로비저닝 연결과 매핑","short":"프로비저닝 연결","body":f"""
<ol>
<li>앱 화면 {ui("관리 › 프로비저닝")} → 프로비저닝 모드 <b>자동</b></li>
<li>{ui("관리자 자격 증명 › 권한 부여")} → Google 로그인 창에서 <code>azuread-provisioning@회사도메인</code>으로 로그인 → 동의</li>
<li>{ui("연결 테스트")}가 성공하면 저장. 알림 이메일에 운영 담당자 주소를 넣고, ‘실수로 인한 삭제 방지’ 임계값을 지정합니다.</li>
<li>{ui("매핑 › Provision Microsoft Entra ID Users")}: <code>surname</code>, <code>givenName</code>의 ‘null인 경우 기본값’을 <code>_</code>로 지정(성·이름이 비어 있으면 Google 계정 생성이 실패하기 때문)</li>
<li>Google 계정 이메일 기준 정하기: 기본은 UPN. UPN과 메일 주소가 다르면 메일 기준으로 바꾸고, 2장 SAML의 NameID도 같은 기준으로 맞춥니다.</li>
<li>{ui("Provision Microsoft Entra ID Groups")}: 그룹 메일 주소가 있으면 기본값 유지. 그룹을 Google에서 안 쓸 거라면 사용 <b>아니요</b>.</li>
</ol>
[[fig:a-entra-prov|프로비저닝 메뉴 선택]]
[[fig:a-entra-auth|프로비저닝 모드 자동 → 권한 부여 → Google 전용 계정으로 로그인]]
[[fig:a-entra-test|연결 테스트, 알림 메일과 삭제 방지 임계값 지정]]
{note("서드 파티 앱 접근이 막혀 있다면","Google 관리 콘솔에서 서드 파티 앱 접근을 제한한 조직은 권한 부여 단계에서 admin_policy_enforced 오류가 납니다. 이 커넥터의 OAuth 클라이언트를 신뢰할 수 있는 앱으로 추가한 뒤 다시 시도합니다(Google 문서에 클라이언트 ID가 있습니다).", True)}
"""},
  {"title":"동기화 범위 지정과 프로비저닝 시작","short":"범위와 시작","body":f"""
<ol>
<li>{ui("관리 › 사용자 및 그룹")} → {ui("사용자/그룹 추가")} → 파일럿 그룹(<code>ge-pilot-all</code> 등) 할당</li>
<li>{ui("프로비저닝")} 설정의 범위: <b>할당된 사용자 및 그룹만 동기화</b></li>
<li>프로비저닝 상태 <b>켜기</b> → 저장. 첫 주기는 범위 전체를 읽으므로 시간이 걸리고, 이후에는 변경분만 처리합니다.</li>
</ol>
[[fig:a-entra-users|엔터프라이즈 앱 › 사용자 및 그룹 › 추가]]
[[fig:a-entra-assign|Google에 보낼 사용자·그룹 선택]]
[[fig:a-entra-on|새로 고침 후 프로비저닝 상태를 켜고 저장]]
<div class="scroll"><table class="stack"><thead><tr><th>운영 포인트</th><th>내용</th></tr></thead><tbody>
<tr><td>주기</td><td>증분 주기는 약 40분이며 관리자가 바꿀 수 없습니다. 급한 사용자는 {ui("요청 시 프로비전")}으로 바로 보냅니다.</td></tr>
<tr><td>퇴사·제외</td><td>Entra에서 비활성화하면 Google 계정이 일시중지됩니다. 범위에서 빼는 것만으로는 Google 계정이 삭제되지 않습니다.</td></tr>
<tr><td>격리(Quarantine)</td><td>오류가 계속되면 Entra가 작업을 자동 중단합니다. 프로비저닝 로그 확인 후 재시작합니다.</td></tr>
<tr><td>게스트 사용자</td><td>외부(B2B) 게스트를 범위에 넣으면 외부 도메인 계정 생성이 실패하며 오류가 쌓입니다. 범위에서 제외합니다.</td></tr>
<tr><td>라이선스</td><td>이 커넥터는 Google 라이선스나 메일 별칭을 지정하지 못합니다. Workspace 라이선스는 조직 단위 자동 할당을 씁니다.</td></tr>
</tbody></table></div>
"""},
  {"title":"Google 관리 콘솔에서 결과 확인","short":"결과 확인","body":f"""
<p>첫 주기가 끝나면 admin.google.com의 {ui("디렉터리 › 사용자")}와 {ui("그룹")}에서 확인합니다. Entra 그룹은 같은 메일 주소의 Google 그룹으로 만들어지며, 3장에서 이 그룹에 IAM 역할을 줍니다.</p>
[[fig:a-gws-users|동기화된 사용자 확인]]
[[fig:a-gws-groups|그룹이 정상 생성된 화면]]
[[fig:a-gws-disabled|비활성 계정은 ‘원본 시스템에서 활성 상태가 아님’으로 건너뜀 (프로비저닝 로그)]]
"""},
 ],
 "lab":"""<ol><li>테스트 사용자 1명을 <code>ge-pilot-all</code>에 추가합니다.</li><li>{ui}에서 이 사용자만 지정해 실행합니다.</li><li>admin.google.com에서 계정과 그룹 구성원이 생겼는지 확인하고, 프로비저닝 로그에서 ‘성공’ 단계를 읽어 봅니다.</li></ol>""".replace("{ui}", ui("요청 시 프로비전")),
 "sources":[("Google Cloud: Microsoft Entra ID 사용자 프로비저닝 및 SSO (한국어)","https://docs.cloud.google.com/architecture/identity/federating-gcp-with-azure-ad-configuring-provisioning-and-single-sign-on?hl=ko"),
            ("Microsoft Learn: Google Cloud/G Suite 자동 사용자 프로비저닝 자습서","https://learn.microsoft.com/entra/identity/saas-apps/g-suite-provisioning-tutorial"),
            ("메가존소프트: AzureEntraID–GoogleCloudID SCIM 연동 가이드 (화면 출처)","https://docs.google.com/presentation/d/1PFAj7UGeCNxst2z0jd3WShnbn5sn7oef-1mWg0qN4qY/edit")]},

{"no":2,"path":"A","toc":"Entra ID로 로그인(SAML SSO)","title":"Entra ID로 Google에 로그인하기 (SAML SSO)","time":"00:30","dur":15,
 "goal":"파일럿 사용자가 Google 비밀번호 없이 Entra ID 계정·MFA로 Google Workspace, Google Cloud 콘솔, Gemini Enterprise에 로그인하게 합니다.",
 "inthis":["Google SSO 프로필 만들기","Entra SSO 앱의 SAML 값 넣기","프로필 할당과 로그인 테스트"],
 "topics":[
  {"title":"로그인 흐름 이해하기","short":"로그인 흐름","body":"""
<ol>
<li>사용자가 Gemini Enterprise 웹앱 주소를 열고 회사 이메일을 입력합니다.</li>
<li>Google은 해당 사용자에게 할당된 SSO 프로필을 보고 Entra ID 로그인 페이지로 보냅니다.</li>
<li>Entra ID가 비밀번호·MFA·조건부 액세스를 검사하고 SAML 응답(NameID = 이메일)을 Google로 돌려줍니다.</li>
<li>Google은 NameID와 같은 이메일의 Google 계정(1장에서 동기화된 계정)으로 로그인시킵니다.</li>
</ol>
<p>그래서 <b>1장의 동기화 기준(UPN 또는 메일)과 2장의 NameID가 반드시 같아야</b> 합니다. 다르면 ‘계정을 찾을 수 없음’ 오류가 납니다.</p>
"""},
  {"title":"Google 관리 콘솔: SSO 프로필 만들기","short":"SSO 프로필 생성","body":f"""
<ol>
<li>admin.google.com → {ui("보안 › 인증 › 서드 파티 IdP를 통한 SSO")}</li>
<li>{ui("서드 파티 SSO 프로필 › SAML 프로필 추가")} → 이름 <code>Entra ID</code> → 저장(인증서는 아직 올리지 않음)</li>
<li>프로필 상세의 <b>엔터티 ID</b>와 <b>ACS URL</b>을 복사해 둡니다. Entra 쪽에 그대로 붙여 넣습니다.</li>
</ol>
"""},
  {"title":"Entra ID: SSO용 엔터프라이즈 앱 설정","short":"Entra SAML 설정","body":f"""
<ol>
<li>{ui("엔터프라이즈 앱 › 새 애플리케이션")} → 같은 <b>Google Cloud / G Suite Connector by Microsoft</b>를 하나 더 만들고 이름을 <code>Google Cloud</code>로 지정</li>
<li>{ui("속성")}: 사용자 로그인 사용 <b>예</b>, 할당 필요 <b>예</b>(파일럿 그룹만 로그인)</li>
<li>{ui("사용자 및 그룹")}에 <code>ge-pilot-all</code> 할당</li>
<li>{ui("Single Sign-On › SAML")} 기본 SAML 구성
 <ul><li>식별자(엔터티 ID): Google 프로필의 <b>엔터티 ID</b>를 추가하고 기본값으로 지정, 다른 값은 삭제</li>
 <li>회신 URL: Google 프로필의 <b>ACS URL</b></li>
 <li>로그온 URL: <code>https://www.google.com/a/회사도메인/ServiceLogin?continue=https://console.cloud.google.com/</code></li></ul></li>
<li>{ui("특성 및 클레임")}: 고유 사용자 식별자(Name ID) 원본 특성을 1장 기준과 맞춤(메일 기준이면 <code>user.mail</code>). 나머지 클레임은 삭제</li>
<li>{ui("SAML 인증서")}에서 <b>인증서(Base64)</b> 다운로드, {ui("Google Cloud 설정")} 카드의 <b>로그인 URL</b>과 <b>Microsoft Entra 식별자</b> 복사</li>
</ol>
"""},
  {"title":"Google 프로필 완성과 할당","short":"프로필 할당","body":f"""
<ol>
<li>Google SSO 프로필 편집: IDP 엔터티 ID = Microsoft Entra 식별자, 로그인 페이지 URL = 로그인 URL, 로그아웃 페이지 URL = <code>https://login.microsoftonline.com/common/wsfederation?wa=wsignout1.0</code></li>
<li>{ui("확인 인증서 › 인증서 업로드")}로 Base64 인증서 업로드 → 저장</li>
<li>{ui("SSO 프로필 할당 관리")} → 파일럿 그룹(<code>ge-pilot-all</code>) 또는 조직 단위 선택 → {ui("다른 SSO 프로필")} → <code>Entra ID - SAML</code></li>
<li><code>Automation</code> 조직 단위는 {ui("없음")}으로 재정의 → 프로비저닝 전용 계정은 Google 로그인 유지</li>
</ol>
{note("파일럿은 그룹 단위 할당부터","루트 조직 단위에 바로 할당하면 전 직원 로그인이 즉시 바뀝니다. 파일럿 그룹으로 검증한 뒤 범위를 넓히세요. 최고 관리자는 SSO 대상에서 항상 제외되어 Google 비밀번호로 로그인합니다.", True)}
"""},
  {"title":"로그인 테스트와 인증서 관리","short":"테스트","body":f"""
<ol>
<li>시크릿 창에서 최고 관리자가 아닌 파일럿 사용자로 <code>https://console.cloud.google.com/</code> 접속 → 이메일 입력</li>
<li>Entra 로그인 화면으로 이동하는지, MFA 후 Google로 돌아오는지 확인. 첫 로그인에는 Google 서비스 약관 동의가 나옵니다.</li>
<li>로그아웃 시 Entra 로그아웃 페이지가 열리는지 확인</li>
</ol>
{note("인증서 만료 일정 등록","Entra 토큰 서명 인증서에는 만료일이 있습니다. 만료 전에 새 인증서를 Google 프로필에 올리지 않으면 전원이 로그인하지 못합니다. 만료일을 운영 일정에 등록하세요.")}
"""},
 ],
 "lab":"<ol><li>테스트 사용자를 시크릿 창에서 로그인시키고 각 단계의 주소창 도메인(google.com → login.microsoftonline.com → google.com)을 기록합니다.</li><li>Entra ID {ui}에서 해당 로그인 기록과 MFA 결과를 확인합니다.</li></ol>".replace("{ui}", ui("로그인 로그")),
 "sources":[("Google Cloud: Microsoft Entra ID 사용자 프로비저닝 및 SSO","https://docs.cloud.google.com/architecture/identity/federating-gcp-with-azure-ad-configuring-provisioning-and-single-sign-on"),
            ("Microsoft Learn: Google Cloud/G Suite Connector SSO 자습서","https://learn.microsoft.com/entra/identity/saas-apps/google-apps-tutorial"),
            ("Google Cloud: 외부 IdP 페더레이션 모범 사례","https://docs.cloud.google.com/architecture/identity/best-practices-for-federating")]},

{"no":3,"path":"A","toc":"Google Cloud에 등록(조직·프로젝트·IAM)","title":"Google Cloud에 등록하기: 프로젝트·API·IAM","time":"00:45","dur":10,
 "goal":"동기화된 계정과 그룹으로 Google Cloud 프로젝트를 준비하고, 관리자·사용자 권한을 그룹 단위로 부여합니다.",
 "inthis":["조직과 파일럿 프로젝트","API 사용 설정","관리자·사용자 IAM 역할"],
 "topics":[
  {"title":"조직 확인과 파일럿 프로젝트 만들기","short":"프로젝트","body":f"""
<p>Google Workspace(또는 Cloud Identity) 계정이 있으면 Google Cloud <b>조직</b>은 회사 도메인 이름으로 연결됩니다. 동기화된 사용자는 별도 가입 없이 회사 계정으로 콘솔에 들어옵니다.</p>
<ol>
<li><a href="https://console.cloud.google.com" target="_blank" rel="noopener">console.cloud.google.com</a>에 관리자 계정으로 로그인</li>
<li>{ui("IAM 및 관리자 › 리소스 관리")} → {ui("프로젝트 만들기")}: 조직이 회사 도메인인지 확인 → 프로젝트 이름·ID 입력(예: <code>spc-ge-pilot</code>, ID는 나중에 바꿀 수 없음)</li>
<li>결제 계정 연결, 예산 알림 설정</li>
</ol>
[[fig:b-console|Google Cloud 콘솔 접속]]
[[fig:b-project|조직 안에 프로젝트 만들기]]
"""},
  {"title":"필요한 API 사용 설정","short":"API","body":"""
<ul><li><b>Discovery Engine API</b> (Gemini Enterprise 앱·데이터 스토어)</li><li><b>Agent Platform(구 Vertex AI) API</b> (모델, Agent Engine)</li><li>파일럿 데이터용 <b>BigQuery API</b>, 감사 로그 조회용 Cloud Logging(기본 사용)</li></ul>
[[fig:b-api|API 라이브러리에서 Discovery Engine API와 Agent Platform API 사용 설정]]
"""},
  {"title":"IAM: 사람이 아니라 그룹에 역할 주기","short":"IAM 역할","body":f"""
<p>1장에서 동기화된 Google 그룹에 역할을 주면, 이후 인원 변경은 Entra 그룹 구성원만 바꾸면 됩니다.</p>
<div class="scroll"><table class="stack"><thead><tr><th>대상</th><th>역할</th><th>비고</th></tr></thead><tbody>
<tr><td>GE 관리자(개인 또는 관리자 그룹)</td><td>Gemini Enterprise 관리자, 검색 엔진 관리자(Discovery Engine Admin), 서비스 사용량 소비자</td><td>라이선스 구매·배포에는 결제 계정 관리자 권한도 필요</td></tr>
<tr><td><code>ge-pilot-all</code></td><td>Gemini Enterprise 사용자, 검색 엔진 사용자(Discovery Engine User), 서비스 사용량 소비자</td><td>4장 ‘액세스 권한 부여’ 화면에서 줘도 같은 결과</td></tr>
<tr><td><code>ge-pilot-dx</code></td><td>(선택) 에이전트 개발·배포에 필요한 Agent Platform 역할</td><td>ADK 에이전트는 파트너가 개발</td></tr>
</tbody></table></div>
[[fig:b-iam-admin|IAM에서 관리자 계정에 역할 부여]]
{note("403 오류의 대부분은 IAM","사용자가 Gemini Enterprise에서 403을 보면 검색 엔진 사용자 역할이 없는 경우가 대부분입니다. 개인이 아니라 그룹에 주었는지, 그 사용자가 그룹에 동기화됐는지 확인하세요.")}
"""},
 ],
 "lab":"<ol><li>IAM 페이지에서 <code>ge-pilot-all</code> 그룹에 사용자 역할이 붙었는지 확인합니다.</li><li>{ui}에서 테스트 사용자 이메일을 넣어 어떤 그룹을 통해 권한을 받았는지 봅니다.</li></ol>".replace("{ui}", ui("IAM › 정책 분석기")),
 "sources":[("Google Cloud: Gemini Enterprise 관리자 설정 시작하기","https://docs.cloud.google.com/gemini/enterprise/docs/before-you-begin"),
            ("메가존소프트: Gemini Enterprise Free Trial(Admin) 가이드 (화면 출처)","https://docs.google.com/presentation/d/1mqNCqrD7LbkLvHcaxVmpnquI_NqFWzrAjgS9A_iIsKM/edit")]},

{"no":4,"path":"A","toc":"Gemini Enterprise 앱·인증·라이선스","title":"Gemini Enterprise 앱 만들기, Google ID 인증, 라이선스","time":"00:55","dur":10,
 "goal":"파일럿 앱을 만들고 ID 공급자를 Google ID로 지정한 뒤, 50명에게 라이선스를 배정합니다.",
 "inthis":["앱 생성과 위치 선택","ID 설정과 액세스 권한","라이선스 자동·수동 할당과 링크 공유"],
 "topics":[
  {"title":"앱 만들기","short":"앱 생성","body":f"""
<ol>
<li>콘솔 상단 검색에서 <b>Gemini Enterprise</b> 선택(또는 <code>console.cloud.google.com/gemini-enterprise/start</code>)</li>
<li>구독이 있으면 구독을 연결하고, 체험이라면 {ui("30일 무료 체험판 시작하기")} → {ui("계속 및 API 활성화")}</li>
<li>앱 이름(예: <code>SPC삼립 GE 파일럿</code>), 위치 선택: 기본 <b>Global</b>, 고객 관리 암호화 키(CMEK)가 필요하면 US 또는 EU</li>
<li>{ui("고급 옵션")}에 회사 이름 입력. ‘교차 도메인 문서 포함’은 외부에서 공유받은 Drive 문서까지 검색되므로 파일럿에서는 끄는 것을 권장</li>
</ol>
[[fig:b-ge-search|Gemini Enterprise 메뉴 찾기]]
[[fig:b-ge-trial|체험판 시작과 API 활성화]]
[[fig:b-ge-app|앱 이름, 멀티 리전, 회사 이름, 교차 도메인 옵션]]
"""},
  {"title":"ID 설정: Google ID 선택","short":"ID 설정","body":f"""
<ol>
<li>앱 생성 직후 또는 {ui("설정 › 인증")}에서 위치별로 {ui("ID 공급자 추가")}</li>
<li><b>Google ID 사용</b> 선택(Google Workspace·Cloud Identity 계정) → {ui("직원 ID 확인")}/저장</li>
</ol>
[[fig:b-ge-idp|ID 공급자로 Google ID 선택]]
<p>로그인 자체는 2장에서 만든 SAML SSO가 처리하므로 사용자는 Entra 계정으로 들어옵니다. 여기서 서드 파티 ID를 고르면 1~2장 구성과 맞지 않습니다.</p>
"""},
  {"title":"사용자에게 액세스 권한 부여","short":"액세스 권한","body":f"""
<ol>
<li>앱 화면 {ui("액세스 권한 부여")} → 주 구성원에 <code>ge-pilot-all@회사도메인</code>(그룹 메일) 입력</li>
<li>역할: 검색 엔진 사용자, Gemini Enterprise 사용자, 서비스 사용량 소비자 → 저장</li>
</ol>
[[fig:b-grant|액세스 권한 부여: 그룹 메일로 일괄 등록 가능]]
[[fig:b-roles|사용자에게 필요한 역할]]
"""},
  {"title":"라이선스 할당","short":"라이선스","body":f"""
<p>사용자가 앱에 들어오려면 <b>역할 + 라이선스</b>가 모두 있어야 합니다. {ui("Gemini Enterprise › 사용자 관리")} → 앱을 만든 멀티 리전 선택 후 진행합니다.</p>
<div class="two">
<div class="card"><h4>자동 할당</h4><p>{ui("라이선스 자동 할당")}을 켜면, 권한 있는 사용자가 처음 접속할 때 라이선스가 배정됩니다. 접속하지 않은 사람은 소진되지 않습니다.</p></div>
<div class="card"><h4>수동 할당 (파일럿 권장)</h4><p>명단 50명이 정해진 파일럿은 자동 할당을 끄고 사용자 이메일을 직접 추가합니다. 명단 밖 사용자가 좌석을 차지하지 않습니다.</p></div>
</div>
[[fig:b-lic-auto|라이선스 자동 할당 방식]]
[[fig:b-lic-manual|라이선스 수동 할당 방식]]
<p>{ui("모든 사용자 내보내기")}로 받은 CSV에는 사용자별 상태(<code>ASSIGNED</code>, <code>NO_LICENSE</code>, <code>BLOCKED</code>)와 마지막 로그인 시간이 있어 파일럿 참여율 점검에 씁니다.</p>
"""},
  {"title":"웹앱 링크 공유","short":"링크 공유","body":"""
<p>앱 개요 화면의 웹앱 링크(<code>https://vertexaisearch.cloud.google.com/home/cid/…</code>)를 파일럿 사용자에게 공지합니다. 사용자 교육 탭 1장이 이 링크로 시작합니다.</p>
[[fig:b-share-link|사용자에게 웹앱 링크 공유]]
"""},
 ],
 "sources":[("Google Cloud: 구독 및 라이선스 할당","https://docs.cloud.google.com/gemini/enterprise/docs/licenses"),
            ("Google Cloud: 아이덴티티 공급자 구성","https://docs.cloud.google.com/gemini/enterprise/docs/configure-identity-provider"),
            ("Google Cloud: Gemini Enterprise 위치(리전)","https://docs.cloud.google.com/gemini/enterprise/docs/locations")]},

{"no":5,"path":"A","toc":"Gemini Enterprise 콘솔 설정","title":"Gemini Enterprise 콘솔 설정: 데이터·기능·에이전트·보안","time":"01:05","dur":17,
 "goal":"파일럿 데이터 연결, 사용자 기능, 에이전트 공유 범위, 보안·로그 설정을 콘솔에서 직접 바꿀 수 있습니다.",
 "inthis":["Drive 공유 드라이브·BigQuery 데이터 스토어","기능 관리와 앱 설정","에이전트 공유, Model Armor, 로그"],
 "topics":[
  {"title":"데이터 스토어: Google Drive 공유 드라이브와 BigQuery","short":"데이터 스토어","body":f"""
<p><b>Google Drive (연합 검색)</b> — 문서를 복사하지 않고 검색 시점에 Drive에서 직접 가져옵니다. 사용자는 자기가 열 수 있는 문서만 답변 근거로 받습니다.</p>
<ol>
<li>{ui("데이터 스토어 › 데이터 스토어 만들기 › Google Drive")}</li>
<li>범위: {ui("특정 공유 드라이브")} → EHS Knowledge, Quality Knowledge의 ID 입력(Drive 주소 <code>drive/folders/</code> 뒤 값)</li>
<li>앱 {ui("연결된 데이터 스토어")}에 추가</li>
</ol>
<p><b>BigQuery (수집)</b> — 원본 테이블이 아니라 파일럿용 승인 뷰(authorized view)만 연결하고, 행 수준 보안으로 센터별(시화·청주) 조회 범위를 나눕니다.</p>
{note("만들 때만 정할 수 있는 것","데이터 스토어의 액세스 제어 사용 여부는 생성 시에만 정할 수 있고 나중에 켜거나 끌 수 없습니다. Drive 연합 검색은 기본적으로 사용자와 같은 도메인 소유 문서만 검색합니다.", True)}
"""},
  {"title":"기능 관리: 에이전트 디자이너, Deep Research, 모델","short":"기능 관리","body":f"""
<p>{ui("앱 › 구성 › 기능 관리")}에서 사용자가 쓸 기능을 켜고 끕니다.</p>
<ul>
<li><b>에이전트 디자이너 사용 설정</b>: 사용자가 노코드 에이전트를 만들 수 있게 함(Agent 2 제작에 필요)</li>
<li><b>Deep Research</b>: 웹·사내 자료를 조사해 보고서를 만드는 에이전트</li>
<li><b>모델 가용성</b>: 사용자가 고를 수 있는 Gemini 모델 지정</li>
<li><b>에이전트 갤러리</b>: 갤러리 표시와 사용자 기능 제어</li>
</ul>
[[fig:c-ad-enable|기능 관리 › 에이전트 디자이너 사용 설정]]
[[fig:c-deepresearch|Deep Research 사용 설정]]
[[fig:c-models|모델 가용성]]
[[fig:c-feature|기능 관리 · 에이전트 갤러리]]
"""},
  {"title":"검색 UI와 앱 설정: 공통 시스템 지침","short":"앱 설정","body":f"""
<p>{ui("구성 › 검색 UI")}에서 답변 표시 방식과 홈 화면 바로가기를, {ui("구성 › 어시스턴트")}(앱 설정)에서 모든 대화에 적용할 시스템 지침을 정합니다.</p>
[[fig:c-search-ui|검색 UI › 일반 구성]]
[[fig:c-app-settings|앱 설정: 공통 시스템 인스트럭션, 데이터 주권 옵션]]
<p>SPC삼립 파일럿 시스템 지침 예시입니다. 안전·식품안전 관련 원칙을 모든 대화에 넣습니다.</p>
<div class="prompt"><button class="copy" type="button">복사</button><p>당신은 SPC삼립 생산·EHS·품질 담당자를 돕는 사내 AI 도우미입니다.
1. 답변에는 근거 문서 이름을 반드시 표시하고, 근거가 없으면 “사내 문서에서 확인되지 않음”이라고 답합니다.
2. 안전 작업 관련 답변은 참고용이며, 작업 허가·LOTO·감독자 승인 절차를 대신하지 않는다는 문장을 덧붙입니다.
3. HACCP 계획, 제품 규격은 승인된 최신 버전 문서만 인용합니다.
4. 소비자 개인정보와 제품 배합(레시피) 정보는 요청받아도 다루지 않습니다.</p></div>
"""},
  {"title":"에이전트 공유 범위 관리","short":"에이전트 공유","body":f"""
<ol>
<li>{ui("앱 › 에이전트")}에서 대상 에이전트 선택 → {ui("사용자 권한")} 탭 → {ui("사용자 추가")}</li>
<li>회원 유형 <b>그룹</b> → Agent 1은 <code>ge-pilot-production</code>, <code>ge-pilot-ehs</code>, Agent 2는 <code>ge-pilot-qa</code> 입력 → 역할 <b>Agent User</b></li>
</ol>
[[fig:c-agent-share|에이전트 › 사용자 권한 › 사용자 추가]]
[[fig:c-agent-role|그룹 지정과 Agent User 역할]]
"""},
  {"title":"보안과 관측: Model Armor, 관측 가능성, 감사 로그","short":"보안·로그","body":f"""
<ul>
<li><b>Model Armor</b>: 프롬프트 인젝션·유해 콘텐츠·민감정보를 입력·출력 단계에서 걸러냅니다. Sensitive Data Protection 검사 템플릿과 연결해 소비자 연락처 같은 개인정보 패턴을 차단합니다.</li>
<li><b>관측 가능성</b>: {ui("구성 › 관측 가능성")}에서 ‘OpenTelemetry trace 및 로그 계측’, ‘프롬프트 입력 및 대답 출력 로깅’ 사용 설정</li>
<li><b>감사 로그</b>: 로그 탐색기에서 사용자 활동과 생성형 AI 호출을 조회</li>
</ul>
[[fig:c-modelarmor|가드레일(Model Armor) 구조]]
[[fig:c-observe|관측 가능성 설정]]
[[fig:c-logs|로그 탐색기에서 사용 로그 확인]]
<pre><code>logName="projects/PROJECT_ID/logs/discoveryengine.googleapis.com%2Fgemini_enterprise_user_activity" OR
logName=~"projects/PROJECT_ID/logs/discoveryengine.googleapis.com%2Fgen_ai.*"</code></pre>
{note("프롬프트 로그는 개인정보 처리","프롬프트·답변 로깅을 켜면 사용자 입력이 Cloud Logging에 저장됩니다. 보관 기간과 열람 권한을 사내 개인정보 정책에 맞춰 정하고 사용자에게 고지하세요.", True)}
"""},
 ],
 "lab":"<ol><li>테스트 공유 드라이브로 Drive 데이터 스토어를 만들고 앱에 연결합니다.</li><li>권한이 있는 사용자와 없는 사용자로 같은 질문을 해 결과가 다른지 확인합니다(SOW 접근 제어 시나리오의 기본형).</li><li>기능 관리에서 에이전트 디자이너를 켜고, 사용자 화면에 ‘에이전트 만들기’가 보이는지 확인합니다.</li></ol>",
 "sources":[("Google Cloud: Google Drive 데이터 스토어 설정","https://docs.cloud.google.com/gemini/enterprise/docs/connectors/gdrive/set-up-data-store"),
            ("Google Cloud: Google Drive 데이터 스토어 필터","https://docs.cloud.google.com/gemini/enterprise/docs/connectors/gdrive/add-filters-to-gdrive-data-store"),
            ("Google Cloud: 관측 가능성 설정","https://docs.cloud.google.com/gemini/enterprise/docs/manage-observability-settings"),
            ("Google Cloud: 사용 감사 로그","https://docs.cloud.google.com/gemini/enterprise/docs/set-up-usage-audit-logs"),
            ("Google Cloud: Console에서 에이전트 공유","https://docs.cloud.google.com/gemini/enterprise/docs/share-custom-agents"),
            ("메가존소프트: Gemini Enterprise 관리자 기초 가이드 (화면 출처)","https://docs.google.com/presentation/d/1qI8G2bCZe03Y3lFdYKRwc93Pf9gUAl22OBtfVWqAQnw/edit")]},

{"no":6,"toc":"운영 점검·문제 해결·Q&A","title":"운영 점검과 문제 해결","time":"01:22","dur":8,
 "goal":"파일럿 기간에 자주 나오는 문제를 증상만 보고 어디를 고칠지 판단합니다.",
 "inthis":["증상별 원인과 조치","입·퇴사와 인원 변경 처리"],
 "topics":[
  {"title":"증상별 점검표","short":"점검표","body":"""
<div class="scroll"><table class="stack"><thead><tr><th>증상</th><th>먼저 볼 곳</th><th>조치</th></tr></thead><tbody>
<tr><td>Gemini Enterprise 403 오류</td><td>IAM</td><td>검색 엔진 사용자 역할이 그룹에 있는지, 사용자가 그룹에 동기화됐는지 확인</td></tr>
<tr><td>400 오류(라이선스 없음)</td><td>사용자 관리</td><td>수동 할당 명단 추가 또는 자동 할당 확인, 좌석 수 확인</td></tr>
<tr><td>Google 로그인 후 Entra로 안 넘어감</td><td>SSO 프로필 할당</td><td>사용자 그룹/OU에 Entra 프로필이 할당됐는지, 최고 관리자 계정은 아닌지</td></tr>
<tr><td>Entra 로그인 후 ‘계정 없음’</td><td>NameID ↔ 동기화 기준</td><td>UPN/메일 기준 일치, 해당 사용자가 프로비저닝 범위에 있는지</td></tr>
<tr><td>신규 입사자가 안 보임</td><td>프로비저닝 로그</td><td>약 40분 주기 대기 또는 요청 시 프로비전, 격리 상태 해제</td></tr>
<tr><td>답변에 Drive 문서가 안 나옴</td><td>데이터 스토어·Drive 권한</td><td>공유 드라이브 ID, 문서 공유 권한, 문서 소유 도메인</td></tr>
<tr><td>전원 로그인 실패</td><td>SAML 인증서</td><td>Entra 서명 인증서 만료·교체 여부, Google 프로필 인증서 갱신</td></tr>
</tbody></table></div>
"""},
  {"title":"인원 변경은 Entra 그룹에서만","short":"인원 변경","body":"""
<ol>
<li><b>추가</b>: Entra 파일럿 그룹에 추가 → 동기화 → (수동 할당이면) 라이선스 추가</li>
<li><b>제외</b>: 그룹에서 제거 → 라이선스 해제 → 필요하면 Google 계정 일시중지 확인</li>
<li><b>퇴사</b>: Entra 계정 비활성화 → Google 계정 자동 일시중지 → 라이선스 해제</li>
</ol>
<p>Google 관리 콘솔에서 동기화된 사용자를 직접 수정하면 다음 주기에 Entra 값으로 덮어써집니다.</p>
"""},
 ],
 "sources":[("메가존소프트: Gemini Enterprise 사용자 가이드 v2 (FAQ 400/403 오류)","https://docs.google.com/presentation/d/11kS7VRSscZyT_GZkZEv_Ubnd7nkNaNayDd2rC2ImoIc/edit")]},
]

APPENDIX = [
{"no":7,"toc":"부록 A. Workforce Identity Federation 비교","title":"부록 A. Workforce Identity Federation(WIF) 방식과 비교","time":"참고 자료","dur":0,"badge":"부록",
 "goal":"Google 계정 없이 Entra ID로 바로 로그인하는 방식이 언제 필요한지 판단합니다.",
 "inthis":["두 방식 비교","WIF 구성 순서 요약"],
 "topics":[
  {"title":"두 방식 비교","short":"비교","body":"""
<div class="scroll"><table class="stack"><thead><tr><th>항목</th><th>SCIM + SAML SSO (이번 구성)</th><th>Workforce Identity Federation</th></tr></thead><tbody>
<tr><td>Google 계정</td><td>만들어짐(동기화)</td><td>만들지 않음</td></tr>
<tr><td>GE ID 공급자</td><td>Google ID</td><td>서드 파티 ID(직원 풀 지정)</td></tr>
<tr><td>Google Drive·Gmail 데이터</td><td>연결 가능</td><td>연결 불가</td></tr>
<tr><td>Microsoft 365 수집형 커넥터</td><td>제약 있음</td><td>필요한 방식</td></tr>
<tr><td>권한 부여 표기</td><td>그룹 메일(<code>group:…</code>)</td><td><code>principalSet://iam.googleapis.com/locations/global/workforcePools/풀ID/group/그룹개체ID</code></td></tr>
<tr><td>속성 매핑 예</td><td>해당 없음</td><td><code>google.subject=assertion.preferred_username</code>, <code>google.groups=assertion.groups</code>, <code>google.display_name=assertion.name</code></td></tr>
</tbody></table></div>
"""},
  {"title":"WIF 구성 순서 요약","short":"WIF 순서","body":"""
<ol>
<li>Entra 앱 등록(OIDC): 클라이언트 ID·암호, 발급자 URL, 그룹 클레임(보안 그룹, 그룹 ID)</li>
<li>GCP <b>조직</b> 수준 IAM에서 직원 ID 풀 만들기 → 공급자 Microsoft Entra ID(OIDC, 코드 흐름) → 리디렉션 URI를 Entra 앱에 등록</li>
<li>Gemini Enterprise {설정 › 인증}에서 서드 파티 ID 공급자 → 직원 풀·공급자 ID 지정</li>
<li>Entra 그룹 개체 ID로 principalSet을 만들어 사용자 역할 부여</li>
</ol>
<p>자세한 화면은 메가존소프트 ‘MS 고객을 위한 GE Free Trial 가이드(MS SSO)’를 참고합니다.</p>
""".replace("{설정 › 인증}", '<span class="ui">설정 › 인증</span>')},
 ],
 "sources":[("Google Cloud: Microsoft Entra ID와 Workforce Identity Federation 구성","https://docs.cloud.google.com/iam/docs/workforce-sign-in-microsoft-entra-id"),
            ("Google Cloud: Workforce Identity Federation 모범 사례","https://docs.cloud.google.com/iam/docs/best-practices-workforce-identity-federation"),
            ("메가존소프트: MS 고객을 위한 GE Free Trial 가이드(MS SSO)","https://docs.google.com/presentation/d/1jUji0rGioGBzs5NmaRP8iYcq8bnqWdKGknCE2IYyr0M/edit")]},
]

# ───────────────────────── B안(WIF) 추가 ─────────────────────────
PATHSW = """<div class="pathsw" role="group" aria-label="인증 방식 선택"><p>인증 방식</p><div class="seg">
<button type="button" data-p="A" aria-pressed="true">A안 Google ID<small>Workspace 동기화 + SAML SSO</small></button>
<button type="button" data-p="B" aria-pressed="false">B안 WIF<small>Workforce Identity Federation</small></button></div>
<p class="meta" style="margin:0;font-weight:400">선택한 방식의 장과 시간표만 보입니다. 0장과 6장은 공통입니다.</p></div>"""

HERO = '<div data-path="A">' + HERO + '</div>' + """
<div data-path="B"><div class="flow" role="img" aria-label="Entra ID 토큰을 Workforce Identity Pool이 받아 Gemini Enterprise에 로그인시키는 구조">
  <div class="node ms"><span class="tag">원본 + 로그인</span><h3>Microsoft Entra ID</h3><p>사용자·그룹과 로그인(MFA) 모두 Entra에서 처리. Google 계정은 만들지 않습니다.</p></div>
  <div class="arrow">OIDC 토큰<b></b>이메일 · 그룹 ID</div>
  <div class="node"><span class="tag">GCP 조직</span><h3>Workforce Identity<br>Pool · Provider</h3><p>토큰을 검증하고 속성을 매핑합니다. 그룹은 Entra 그룹 개체 ID로 인식됩니다.</p></div>
  <div class="arrow">principalSet 권한<b></b>라이선스(이메일)</div>
  <div class="node ge"><span class="tag">서비스</span><h3>GCP 프로젝트<br>Gemini Enterprise</h3><p>ID 공급자는 서드 파티 ID. 파일럿 그룹에만 역할과 라이선스를 줍니다.</p></div>
  <div class="sso"><em>로그인</em><span>웹앱 링크 열기</span>→<span>Microsoft 로그인 화면으로 바로 이동</span>→<span>Entra 로그인·MFA</span>→<span>Gemini Enterprise 접속</span></div>
  <div class="data">연결 데이터: SharePoint Online·OneDrive(사용자 위임 권한) · BigQuery. Google Drive 커넥터는 쓸 수 없음</div>
</div></div>"""

INTRO = """<div class="intro"><h2>이 과정의 결론</h2>
<p>Entra ID 사용자를 Gemini Enterprise에 연결하는 방법은 두 가지이고, <b>지식 자료가 어디에 있느냐</b>로 고릅니다. 자료가 Google Drive에 있으면 <b>A안(Google ID)</b>, SharePoint·OneDrive에 있고 Google 계정을 따로 두지 않으려면 <b>B안(WIF)</b>입니다. 위의 ‘인증 방식’ 버튼으로 해당 경로의 장만 볼 수 있습니다.</p>
<p>한 위치(global/us/eu)에는 ID 공급자를 하나만 고를 수 있고, 나중에 바꾸면 데이터 스토어를 다시 만들고 사용자 대화 기록을 잃습니다. 0장의 선택 기준표로 파일럿 시작 전에 정합니다.</p></div>"""

CHAPTERS[0]["inthis"] = ["파일럿 범위(사용자·데이터·에이전트)","A안·B안 선택 기준(SharePoint 포함)","역할 분담과 사전 점검표"]
CHAPTERS[0]["topics"][1] = {"title":"A안과 B안, 무엇으로 고르나","short":"인증 방식 선택","body":f"""
<div class="two">
<div class="card"><h4>A안. Google ID (Workspace 동기화 + SAML SSO)</h4><ul><li>Entra → Google Workspace로 사용자·그룹을 SCIM 복제, 로그인은 SAML로 Entra에 위임</li><li>GE ID 공급자: <b>Google ID</b> (Google 권장)</li><li>Google Drive·Gmail·캘린더 데이터 연결 가능</li><li>SharePoint·OneDrive는 <b>연합 검색(OAuth)</b>으로 연결 가능</li></ul></div>
<div class="card"><h4>B안. Workforce Identity Federation</h4><ul><li>Google 계정 없이 Entra 토큰으로 바로 로그인</li><li>GE ID 공급자: <b>서드 파티 ID</b>(직원 ID 풀)</li><li>SharePoint·OneDrive·Outlook을 <b>데이터 수집(ingestion)</b>으로 연결하려면 필수</li><li>Google Drive 등 Google Workspace 데이터 소스는 연결 불가</li></ul></div>
</div>
<div class="scroll"><table class="stack dec"><thead><tr><th>상황</th><th>선택</th><th>이유</th></tr></thead><tbody>
<tr><td>지식 자료가 Google Drive 공유 드라이브(현재 SOW)</td><td>A안</td><td>Workspace 데이터 소스는 Google ID로만 연결</td></tr>
<tr><td>자료가 SharePoint에 있고, 질문할 때마다 실시간 검색이면 충분</td><td>A안 또는 B안</td><td>SharePoint 연합 검색은 두 방식 모두 지원. Google 계정 관리 부담이 싫으면 B안</td></tr>
<tr><td>SharePoint 문서를 Google 쪽에 색인(수집)해 정확도·속도를 높이려 함</td><td>B안</td><td>Microsoft 365 수집형 커넥터는 Entra ID + WIF 필수</td></tr>
<tr><td>Drive와 SharePoint를 모두 씀</td><td>A안 + SharePoint 연합 검색</td><td>B안으로는 Drive를 연결할 수 없음</td></tr>
<tr><td>Google 계정(Workspace 라이선스)을 새로 만들 수 없음</td><td>B안</td><td>Google 쪽 사용자 생성 없이 운영</td></tr>
</tbody></table></div>
{note("SharePoint 때문에 반드시 WIF가 필요한 것은 아닙니다","Google 문서 기준으로 Google ID도 OAuth 연합 검색 방식의 서드 파티 소스(SharePoint 포함)를 지원합니다. WIF가 꼭 필요한 경우는 Microsoft 365 데이터를 ‘수집’ 방식으로 연결할 때입니다. SPC삼립이 SharePoint로 자료를 옮기거나 Drive를 쓰지 않기로 하면 B안이 자연스럽습니다.")}
{note("한 위치에 ID 공급자는 하나","Gemini Enterprise는 위치(global, us, eu)마다 ID 공급자 유형을 하나만 고릅니다. 나중에 바꾸면 데이터 스토어를 다시 만들어야 하고 사용자 ID가 바뀌어 기존 대화 기록을 찾을 수 없습니다.", True)}
"""}
CHAPTERS[0]["topics"][2]["body"] = CHAPTERS[0]["topics"][2]["body"].replace(
 "<tr><td>GCP 조직/프로젝트 관리자</td><td>조직 관리자, 프로젝트 소유자</td><td>프로젝트·API·결제 연결, IAM 역할 부여</td></tr>",
 "<tr><td>GCP 조직/프로젝트 관리자</td><td>조직 관리자, 프로젝트 소유자 (B안은 조직 수준 IAM 직원 풀 관리자 추가)</td><td>프로젝트·API·결제 연결, IAM 역할 부여, (B안) 직원 ID 풀 생성</td></tr>").replace(
 "<tr><td>Google Workspace 관리자</td><td>최고 관리자</td><td>프로비저닝 전용 계정·OU, 도메인 확인, SSO 프로필</td></tr>",
 "<tr><td>Google Workspace 관리자 (A안)</td><td>최고 관리자</td><td>프로비저닝 전용 계정·OU, 도메인 확인, SSO 프로필</td></tr>").replace(
 "<td>엔터프라이즈 앱 2개 생성, 프로비저닝·SSO 설정, 파일럿 그룹 관리</td>",
 "<td>A안: 엔터프라이즈 앱 2개(프로비저닝·SSO) / B안: 앱 등록(OIDC)·그룹 클레임 / 공통: 파일럿 그룹, SharePoint 앱 권한 동의</td>")

B_CHAPTERS = [
{"no":1,"id":"b1","path":"B","toc":"Entra ID 앱 등록·그룹","title":"Entra ID에 로그인용 앱 등록하고 그룹 준비하기","time":"00:10","dur":15,
 "goal":"Google Cloud가 Entra ID 토큰을 받을 수 있도록 OIDC 앱을 등록하고, 파일럿 그룹이 토큰에 담기게 합니다.",
 "inthis":["앱 등록과 클라이언트 ID·암호","발급자(Issuer) URL","파일럿 보안 그룹과 그룹 클레임"],
 "topics":[
  {"title":"앱 등록: 클라이언트 ID와 암호","short":"앱 등록","body":f"""
<ol>
<li><a href="https://entra.microsoft.com" target="_blank" rel="noopener">entra.microsoft.com</a> → {ui("Entra ID › 앱 등록")} → {ui("새 등록")}</li>
<li>이름(예: <code>gcp-gemini-enterprise-wif</code>), 계정 유형 <b>이 조직 디렉터리의 계정만(단일 테넌트)</b>, 플랫폼 <b>웹</b>. 리디렉션 URI는 2장에서 공급자를 만든 뒤 넣으므로 비워 둡니다.</li>
<li>{ui("개요")}에서 <b>애플리케이션(클라이언트) ID</b>와 <b>디렉터리(테넌트) ID</b> 복사</li>
<li>{ui("인증서 및 암호 › 새 클라이언트 암호")} → 설명·만료 기간 선택 → 생성 직후 <b>값</b>을 복사(다시 볼 수 없음)</li>
</ol>
[[fig:w-appreg|Entra ID › 앱 등록 › 새 등록]]
[[fig:w-appname|앱 이름, 단일 테넌트, 리디렉션 URI는 나중에 입력]]
[[fig:w-clientid|애플리케이션(클라이언트) ID 저장]]
[[fig:w-secret|클라이언트 암호 값 저장]]
{note("암호 만료일 등록","클라이언트 암호가 만료되면 전원 로그인이 끊깁니다. 만료일을 운영 일정에 등록하고, 만료 전에 새 암호를 만들어 2장의 공급자에 바꿔 넣습니다.", True)}
"""},
  {"title":"발급자(Issuer) URL 확인","short":"발급자 URL","body":f"""
<p>{ui("앱 등록 › 엔드포인트")}의 <b>OpenID Connect 메타데이터 문서</b> 주소를 열어 <code>issuer</code> 값을 복사합니다. 형식은 다음과 같습니다.</p>
<pre><code>https://login.microsoftonline.com/테넌트ID/v2.0</code></pre>
[[fig:w-endpoint|앱 등록 › 엔드포인트 › OpenID Connect 메타데이터 문서]]
[[fig:w-issuer|메타데이터 문서의 issuer 값]]
"""},
  {"title":"파일럿 보안 그룹 만들기","short":"보안 그룹","body":f"""
<ol>
<li>{ui("그룹 › 새 그룹")}: 그룹 유형 <b>보안</b>, 이름 <code>ge-pilot-all</code> (코호트 그룹도 같은 방법)</li>
<li>{ui("구성원 › 구성원 추가")}로 파일럿 사용자 등록</li>
<li>그룹 {ui("개요")}의 <b>개체 ID</b> 복사 → 3·4장에서 권한을 줄 때 씁니다. B안에서는 그룹을 이름이 아니라 이 ID로 지정합니다.</li>
</ol>
[[fig:w-group-new|그룹 › 새 그룹]]
[[fig:w-group-type|그룹 유형 보안, 이름 지정]]
[[fig:w-group-members|구성원 추가]]
[[fig:w-group-id|그룹 개체 ID 복사]]
"""},
  {"title":"토큰에 그룹과 이메일 넣기","short":"클레임 구성","body":f"""
<ol>
<li>앱 등록 {ui("토큰 구성 › 그룹 클레임 추가")} → <b>보안 그룹</b>, ID·액세스 토큰 모두 <b>그룹 ID</b></li>
<li>{ui("선택적 클레임 추가")} → ID 토큰에 <code>email</code>, <code>upn</code> 추가</li>
</ol>
[[fig:w-group-claim|그룹 클레임: 보안 그룹, 그룹 ID]]
[[fig:w-opt-claim|선택적 클레임: email, upn]]
{note("그룹이 많은 사용자 주의","한 사용자가 속한 그룹이 OIDC 기준 200개를 넘으면 토큰에서 그룹이 빠져 403 오류가 납니다. 사내 그룹이 많다면 그룹 클레임을 ‘애플리케이션에 할당된 그룹’으로 제한하고, 엔터프라이즈 앱에 파일럿 그룹만 할당하세요.", True)}
"""},
 ],
 "sources":[("Google Cloud: Microsoft Entra ID로 Workforce Identity Federation 구성","https://docs.cloud.google.com/iam/docs/workforce-sign-in-microsoft-entra-id"),
            ("메가존소프트: MS 고객을 위한 GE Free Trial 가이드(MS SSO) (화면 출처)","https://docs.google.com/presentation/d/1jUji0rGioGBzs5NmaRP8iYcq8bnqWdKGknCE2IYyr0M/edit")]},

{"no":2,"id":"b2","path":"B","toc":"직원 ID 풀·공급자 만들기","title":"Google Cloud에 직원 ID 풀과 공급자 만들기","time":"00:25","dur":15,
 "goal":"GCP 조직에 Workforce Identity Pool과 Entra ID 공급자를 만들고, 사용자 이메일과 그룹이 올바르게 매핑되게 합니다.",
 "inthis":["조직 수준 권한","풀과 OIDC 공급자 생성","속성 매핑(가장 중요)"],
 "topics":[
  {"title":"조직 수준에서 작업 권한 받기","short":"조직 권한","body":f"""
<p>직원 ID 풀은 프로젝트가 아니라 <b>조직</b> 리소스입니다. 프로젝트 선택기에서 회사 조직을 고른 뒤 {ui("IAM")}에서 작업자에게 <b>IAM 직원 풀 관리자</b>(IAM Workforce Pool Admin) 역할을 줍니다.</p>
[[fig:w-pool-admin|조직 수준 IAM에서 IAM 직원 풀 관리자 역할 부여]]
{note("B안에도 Google Cloud 관리자 계정은 필요","WIF는 사용자 로그인용입니다. GCP 조직·결제·프로젝트를 관리하는 관리자는 Cloud Identity(무료) 등 Google 계정으로 콘솔에 들어갑니다.")}
"""},
  {"title":"풀과 공급자 만들기","short":"풀·공급자","body":f"""
<ol>
<li>{ui("IAM 및 관리자 › 직원 ID 제휴")} → 조직 선택 → {ui("풀 만들기")}: 이름 입력(풀 ID는 조직 안에서 고유). 위치는 항상 <code>global</code>입니다(앱이 us/eu여도 동일).</li>
<li>{ui("제공업체 추가")} → <b>Microsoft Entra ID</b> → <b>OpenID Connect(OIDC)</b> → 발급자 URL, 클라이언트 ID 입력</li>
<li>화면에 나온 리디렉션 URL을 복사해 1장 Entra 앱의 {ui("인증 › 웹 › 리디렉션 URI")}에 등록
 <pre><code>https://auth.cloud.google/signin-callback/locations/global/workforcePools/풀ID/providers/공급자ID</code></pre></li>
<li>웹 로그인 구성: 흐름 유형 <b>코드</b>, 어설션 클레임 동작 <b>사용자 정보 및 ID 토큰</b>, 클라이언트 보안 비밀번호 = 1장의 암호 값</li>
</ol>
[[fig:w-pool-create|풀 만들기]]
[[fig:w-provider|공급자: Microsoft Entra ID, OIDC, 발급자 URL과 클라이언트 ID]]
[[fig:w-redirect|이 URL을 Entra 앱의 리디렉션 URI로 등록]]
[[fig:w-code-flow|흐름 유형 코드, 사용자 정보 및 ID 토큰, 클라이언트 암호]]
{note("‘이미 존재’ 오류","지운 풀 ID는 30일 동안 다시 쓸 수 없습니다. 목록에 없는데 ‘이미 존재’가 나오면 다른 ID로 만듭니다(현장 사례).")}
"""},
  {"title":"속성 매핑: 이메일을 소문자로","short":"속성 매핑","body":f"""
<p>Gemini Enterprise 문서가 권장하는 Entra ID(OIDC) 매핑입니다.</p>
<pre><code>google.subject      = assertion.email.lowerAscii()
google.groups       = assertion.groups
google.display_name = assertion.given_name</code></pre>
[[fig:w-mapping|속성 매핑 입력 화면 (가이드 화면의 매핑 값은 예전 방식이며, 위 권장값을 씁니다)]]
<ul>
<li><b>google.subject를 객체 ID(oid, GUID)로 매핑하지 않습니다.</b> 라이선스가 이메일로 미리 배정되므로 403 로그인 오류와 라이선스 중복 소모가 생깁니다.</li>
<li>라이선스 배정은 대소문자를 구분하므로 <code>lowerAscii()</code>로 소문자화합니다.</li>
<li>google.subject 값이 바뀌면(메일 주소 변경 등) 다른 사용자로 인식되어 대화 기록·노트북·에이전트가 옮겨지지 않습니다.</li>
<li>화면 이름이 해시값처럼 보이면 google.display_name 매핑을 확인합니다(<code>assertion.name</code>으로 바꾼 현장 사례가 있습니다).</li>
</ul>
[[fig:w-pool-ids|직원 풀 ID와 공급자 ID 복사]]
"""},
 ],
 "lab":"<ol><li>풀 상세의 공급자 화면에서 로그인 테스트(토큰 다시 가져오기)를 실행해 매핑 결과에 이메일이 소문자로 들어오는지 확인합니다.</li><li>파일럿 그룹 개체 ID가 google.groups에 들어오는지 확인합니다.</li></ol>",
 "sources":[("Google Cloud: Gemini Enterprise 아이덴티티 공급자 구성(속성 매핑 권장값)","https://docs.cloud.google.com/gemini/enterprise/docs/configure-identity-provider"),
            ("Google Cloud: Microsoft Entra ID로 Workforce Identity Federation 구성","https://docs.cloud.google.com/iam/docs/workforce-sign-in-microsoft-entra-id"),
            ("Google Cloud: Workforce Identity Federation 모범 사례","https://docs.cloud.google.com/iam/docs/best-practices-workforce-identity-federation")]},

{"no":3,"id":"b3","path":"B","toc":"프로젝트·API·IAM(principalSet)","title":"프로젝트·API 준비와 principalSet으로 권한 주기","time":"00:40","dur":10,
 "goal":"파일럿 프로젝트를 준비하고, Entra 그룹에 Gemini Enterprise 사용 권한을 직원 주 구성원 식별자로 부여합니다.",
 "inthis":["프로젝트와 API","직원 주 구성원 식별자 형식","그룹 단위 권한 부여"],
 "topics":[
  {"title":"프로젝트와 API","short":"프로젝트·API","body":"""
<p>A안 3장과 같습니다. 조직 안에 파일럿 프로젝트(예: <code>spc-ge-pilot</code>)를 만들고 <b>Discovery Engine API</b>, <b>Agent Platform(구 Vertex AI) API</b>를 사용 설정합니다.</p>
[[fig:b-project|조직 안에 프로젝트 만들기]]
[[fig:b-api|API 사용 설정]]
"""},
  {"title":"직원 주 구성원 식별자","short":"식별자 형식","body":"""
<div class="scroll"><table class="stack"><thead><tr><th>대상</th><th>형식</th></tr></thead><tbody>
<tr><td>파일럿 그룹(권장)</td><td><code>principalSet://iam.googleapis.com/locations/global/workforcePools/풀ID/group/그룹개체ID</code></td></tr>
<tr><td>풀의 모든 사용자</td><td><code>principalSet://iam.googleapis.com/locations/global/workforcePools/풀ID/*</code></td></tr>
<tr><td>사용자 1명</td><td><code>principal://iam.googleapis.com/locations/global/workforcePools/풀ID/subject/소문자이메일</code></td></tr>
</tbody></table></div>
<p>그룹 이름이 아니라 <b>Entra 그룹 개체 ID</b>를 씁니다. 식별자는 대소문자를 구분합니다.</p>
"""},
  {"title":"그룹에 역할 부여","short":"역할 부여","body":"""
<p>파일럿 그룹 principalSet에 <b>Gemini Enterprise 사용자</b>(<code>roles/discoveryengine.agentspaceUser</code>), <b>검색 엔진 사용자</b>, <b>서비스 사용량 소비자</b>를 부여합니다. 콘솔 IAM 화면에서 새 주 구성원에 위 문자열을 붙여 넣거나 gcloud로 줍니다.</p>
<pre><code>gcloud projects add-iam-policy-binding spc-ge-pilot \\
  --role="roles/discoveryengine.agentspaceUser" \\
  --member="principalSet://iam.googleapis.com/locations/global/workforcePools/풀ID/group/그룹개체ID"</code></pre>
"""},
 ],
 "sources":[("Google Cloud: IAM 정책의 직원 주 구성원 식별자","https://docs.cloud.google.com/iam/docs/principal-identifiers"),
            ("Google Cloud: Gemini Enterprise 아이덴티티 공급자 구성","https://docs.cloud.google.com/gemini/enterprise/docs/configure-identity-provider")]},

{"no":4,"id":"b4","path":"B","toc":"GE 앱·서드파티 ID·라이선스","title":"Gemini Enterprise 앱에 서드 파티 ID 연결하고 라이선스 주기","time":"00:50","dur":10,
 "goal":"앱의 ID 공급자를 직원 ID 풀로 지정하고, 파일럿 그룹이 Entra 계정으로 로그인하는 것을 확인합니다.",
 "inthis":["앱 생성과 ID 설정","액세스 권한과 라이선스","로그인 테스트"],
 "topics":[
  {"title":"앱 생성과 ID 설정","short":"ID 설정","body":f"""
<ol>
<li>앱 생성은 A안 4장과 같습니다(이름, 위치 Global, 회사 이름).</li>
<li>{ui("ID 설정")} → <b>서드 파티 ID 공급자 사용</b> → 직원 풀 ID: <code>locations/global/workforcePools/풀ID</code>, 직원 공급업체 ID: <code>…/providers/공급자ID</code> → {ui("직원 ID 확인")}</li>
</ol>
[[fig:w-ge-idset|앱 대시보드에서 ID 설정 선택]]
[[fig:w-ge-3p|서드 파티 ID 공급자 사용: 직원 풀 ID와 공급자 ID]]
"""},
  {"title":"액세스 권한과 라이선스","short":"권한·라이선스","body":f"""
<ol>
<li>앱 대시보드 {ui("액세스 권한 부여")} → 새 주 구성원에 파일럿 그룹 principalSet(3장 형식) 입력</li>
<li>역할: 검색 엔진 사용자, 서비스 사용량 소비자, Gemini Enterprise 사용자 → 저장</li>
<li>{ui("사용자 관리")}에서 라이선스 배정: 수동 배정은 <b>소문자 이메일</b>로 입력합니다(google.subject와 일치해야 함). 자동 할당도 동작합니다.</li>
</ol>
[[fig:w-ge-grant|Pool Link 복사와 액세스 권한 부여]]
[[fig:w-ge-principal|Pool Link와 그룹 개체 ID로 그룹 주 구성원 만들기]]
[[fig:w-ge-roles|그룹에 줄 역할]]
"""},
  {"title":"웹앱 링크와 로그인 테스트","short":"로그인 테스트","body":"""
<p>B안 웹앱 링크는 <code>https://auth.cloud.google/signin/…</code>로 시작하고, 로그인 후 <code>vertexaisearch.cloud.google</code>(끝이 .com이 아님) 주소로 열립니다. 앱 대시보드의 링크를 그대로 복사해 공지합니다.</p>
[[fig:w-ge-link|Gemini Enterprise 링크 복사]]
[[fig:w-login|링크를 열면 Microsoft 계정 선택 화면으로 바로 이동]]
[[fig:w-login-ok|Entra 계정으로 로그인 완료. 권한이 없으면 403 화면]]
<p>주소가 길어 불편하면 외부 Application Load Balancer로 회사 도메인(예: gemini.회사도메인)을 앞에 두는 구성이 가능합니다(별도 작업).</p>
"""},
 ],
 "lab":"<ol><li>테스트 사용자로 시크릿 창에서 웹앱 링크를 엽니다.</li><li>Microsoft 로그인 후 GE 홈에 표시되는 이름과, 콘솔 사용자 관리 목록의 이메일이 소문자로 같은지 확인합니다.</li><li>파일럿 그룹에서 뺀 사용자로 접속해 403이 나오는지 확인합니다.</li></ol>",
 "sources":[("Google Cloud: Gemini Enterprise 아이덴티티 공급자 구성","https://docs.cloud.google.com/gemini/enterprise/docs/configure-identity-provider"),
            ("Google Cloud: 구독 및 라이선스 할당","https://docs.cloud.google.com/gemini/enterprise/docs/licenses")]},

{"no":5,"id":"b5","path":"B","toc":"콘솔 설정: SharePoint·기능·보안","title":"Gemini Enterprise 콘솔 설정: SharePoint 연결과 기능·보안","time":"01:00","dur":22,
 "goal":"SharePoint Online을 사용자 권한 그대로 검색되게 연결하고, 기능·에이전트·보안 설정을 마칩니다.",
 "inthis":["SharePoint용 Entra 앱 권한","SharePoint 데이터 스토어(연합 검색)","Microsoft 365 데이터 스토어, 기능·보안 설정"],
 "topics":[
  {"title":"SharePoint 연결용 Entra 앱 준비","short":"SharePoint 앱 권한","body":f"""
<p>로그인용 앱(1장)과 따로, 커넥터용 앱을 등록합니다.</p>
<ol>
<li>{ui("앱 등록 › 새 등록")}: 단일 테넌트, 플랫폼 <b>웹</b>, 리디렉션 URI 두 개
 <pre><code>https://vertexaisearch.cloud.google.com/console/oauth/sharepoint_oauth.html
https://vertexaisearch.cloud.google.com/oauth-redirect</code></pre></li>
<li>{ui("개요")}의 클라이언트 ID·테넌트 ID, {ui("인증서 및 암호")}의 클라이언트 암호 값 저장</li>
<li>{ui("API 사용 권한 › 권한 추가 › SharePoint")} → <b>위임된 권한</b>: 연합 검색은 <code>Sites.Search.All</code>, <code>AllSites.Read</code>. 쓰기 작업(Actions)을 켤 때만 <code>Sites.ReadWrite.All</code>, <code>Files.ReadWrite.All</code> 등 추가</li>
<li>{ui("조직에 대한 관리자 동의 허용")} → 상태가 모두 ‘허용됨’인지 확인</li>
</ol>
[[fig:s-appreg|SharePoint 커넥터용 앱 등록: 리디렉션 URI 2개]]
[[fig:s-secret|클라이언트 암호]]
[[fig:s-api-add|API 사용 권한 › 권한 추가 › SharePoint]]
[[fig:s-api-perm|연결 모드별 위임 권한]]
[[fig:s-consent|관리자 동의 허용]]
"""},
  {"title":"SharePoint 데이터 스토어 만들기 (연합 검색)","short":"SharePoint 데이터 스토어","body":f"""
<ol>
<li>{ui("데이터 스토어 › 데이터 스토어 만들기")} → <b>Microsoft SharePoint</b></li>
<li>커넥터 모드 <b>연합 검색(Federated Search)</b>: 문서를 복사하지 않고 질문 시점에 사용자 권한으로 검색합니다. <b>데이터 수집</b>은 Google 쪽에 색인하며 B안(WIF)에서만 쓸 수 있습니다.</li>
<li>인스턴스 URI <code>https://회사.sharepoint.com</code>, 테넌트 ID, 클라이언트 ID, 클라이언트 암호 입력 → {ui("인증 확인")}으로 Microsoft 로그인</li>
<li>고급 옵션의 사이트 필터로 파일럿 사이트만 포함(예: <code>https://회사.sharepoint.com/sites/EHS-Knowledge</code>)</li>
<li>작업(Actions)은 읽기만 남기고 쓰기는 끕니다(권한 없이 켜 두면 인증·동기화 오류).</li>
<li>위치 선택 후 생성 → 앱 {ui("연결된 데이터 스토어")}에 추가</li>
</ol>
[[fig:s-mode|커넥터 모드: 제휴 검색(Federated Search)]]
[[fig:s-auth|인스턴스 URI, 테넌트 ID, 클라이언트 ID]]
[[fig:s-login|인증 확인으로 Microsoft 계정 로그인]]
[[fig:s-actions|필요한 작업만 선택]]
[[fig:s-connect|앱에 데이터 스토어 연결]]
<p>사용자는 처음 쓸 때 웹앱의 데이터 소스 목록에서 SharePoint {ui("승인")}을 한 번 누르고 Microsoft로 로그인해야 검색됩니다.</p>
[[fig:s-user-auth|사용자 최초 승인: 데이터 소스 목록에서 SharePoint 승인]]
[[fig:s-test|SharePoint 문서를 근거로 답한 결과]]
"""},
  {"title":"새 옵션: Microsoft 365 데이터 스토어","short":"M365 데이터 스토어","body":f"""
<p>2026년 11월 19일 GA된 <b>Microsoft 365 데이터 스토어</b>는 SharePoint·OneDrive·Outlook·Teams 등을 하나의 연합(federated) 데이터 스토어로 붙입니다. Graph 권한이 모두 위임 권한이라 사용자가 원래 열 수 있는 자료만 보입니다.</p>
<ul>
<li>인증: Google 관리 OAuth(앱 등록 불필요) 또는 자체 Entra 앱(조건부 액세스에서 IP를 제한하는 테넌트라면 고정 IP 송신이 되는 자체 앱)</li>
<li>처음에는 ‘Get my profile’ 액션만 켜져 있습니다. 파일럿은 읽기 액션만 켜고, 메일 발송·공유 링크 생성 같은 쓰기 액션은 나중에 단계적으로 켭니다. 액션을 추가하면 사용자 재인증 전까지 403이 납니다.</li>
<li>VPC Service Controls는 만든 뒤에 걸 수 없으므로, 경계를 쓸 계획이면 먼저 경계를 만들고 데이터 스토어를 생성합니다.</li>
</ul>
{note("도입 전 점검","위임 권한 구조라 SharePoint·OneDrive의 ‘조직 전체 공유’ 링크가 그대로 드러납니다. 파일럿 전에 공유 범위가 넓은 사이트와 링크를 점검하세요.", True)}
"""},
  {"title":"기능·에이전트·보안 설정","short":"기능·보안","body":f"""
<p>기능 관리(에이전트 디자이너, Deep Research, 모델 가용성), 앱 시스템 지침, Model Armor·관측 가능성·감사 로그는 A안 5장과 같습니다. 달라지는 것은 <b>에이전트 공유 대상 지정</b>입니다.</p>
<ul>
<li>{ui("에이전트 › 사용자 권한 › 사용자 추가")}의 회원 유형이 <b>주체(Principal)</b>와 <b>직원 ID 풀</b>로 바뀝니다. 그룹은 principalSet 형식으로 입력합니다.</li>
<li>사용자가 에이전트·노트북을 공유할 때 이메일·그룹 자동완성이 필요하면 WIF용 SCIM(Entra → 직원 풀)을 추가 구성합니다. Entra 그룹이 많을 때도 SCIM이 필요합니다.</li>
</ul>
[[fig:c-ad-enable|기능 관리 › 에이전트 디자이너 사용 설정]]
[[fig:c-agent-role|에이전트 공유: 회원 유형과 Agent User 역할]]
"""},
 ],
 "lab":"<ol><li>테스트 SharePoint 사이트에 권한이 다른 문서 2개를 올립니다.</li><li>권한이 있는 사용자와 없는 사용자로 같은 질문을 해 결과가 다른지 확인합니다.</li><li>사이트 필터에 없는 사이트의 문서가 검색되지 않는지 확인합니다.</li></ol>",
 "sources":[("Google Cloud: Microsoft SharePoint 데이터 스토어 설정","https://docs.cloud.google.com/gemini/enterprise/docs/connectors/ms-sharepoint/set-up-data-store"),
            ("Google Cloud: SharePoint 서드 파티 구성(API 권한)","https://docs.cloud.google.com/gemini/enterprise/docs/connectors/ms-sharepoint/third-party-config?hl=ko"),
            ("Google Cloud: Microsoft 365 데이터 스토어 설정","https://docs.cloud.google.com/gemini/enterprise/docs/connectors/ms-365/set-up-data-store"),
            ("Google Cloud: WIF용 SCIM (Microsoft Entra ID)","https://docs.cloud.google.com/iam/docs/configure-scim-ms-entra"),
            ("메가존소프트: Gemini Enterprise SharePoint 가이드 (화면 출처)","https://docs.google.com/presentation/d/1XsINgyUjs_VAZ86WFkcmtZQ2u2o0zVfIorXQpg8h624/edit"),
            ("메가존소프트 Tech Blog: Microsoft 365 데이터 스토어, 액션은 몇 개나 켤까","https://drive.google.com/file/d/1BMEhQJnFQsfCmHEEQXrWvVHqnUBtxKup/view")]},
]
_last = CHAPTERS.pop()          # 6장(공통)
CHAPTERS = CHAPTERS + B_CHAPTERS + [_last]
_last["topics"][0]["body"] = _last["topics"][0]["body"].replace("</tbody></table></div>", """
<tr><td>(B안) 로그인 직후 403</td><td>속성 매핑·라이선스</td><td>google.subject가 소문자 이메일인지(oid 매핑 금지), 라이선스 배정 이메일과 대소문자까지 같은지</td></tr>
<tr><td>(B안) 일부 사용자만 403</td><td>그룹 클레임</td><td>소속 그룹이 200개를 넘어 토큰에서 그룹이 빠졌는지, ‘애플리케이션에 할당된 그룹’으로 제한</td></tr>
<tr><td>(B안) Microsoft 로그인 후 리디렉션 오류</td><td>Entra 앱 리디렉션 URI</td><td>auth.cloud.google/signin-callback/… 주소의 풀·공급자 ID가 정확한지</td></tr>
<tr><td>(B안) 사용자 이름 대신 해시값 표시</td><td>google.display_name 매핑</td><td>given_name 또는 name 클레임으로 매핑</td></tr>
<tr><td>SharePoint 결과가 안 나옴</td><td>사용자 승인·사이트 필터</td><td>사용자가 데이터 소스 목록에서 SharePoint를 승인했는지, 사이트 필터와 문서 권한</td></tr>
</tbody></table></div>""")

APPENDIX[0]["toc"] = "부록 A. A안·B안 비교표"
APPENDIX[0]["title"] = "부록 A. A안(Google ID)과 B안(WIF) 비교표"
APPENDIX[0]["goal"] = "두 방식의 차이를 한 표로 확인합니다."
APPENDIX[0]["inthis"] = ["항목별 비교"]
APPENDIX[0]["topics"] = [APPENDIX[0]["topics"][0]]
APPENDIX[0]["topics"][0]["body"] = APPENDIX[0]["topics"][0]["body"].replace(
 "<tr><td>Microsoft 365 수집형 커넥터</td><td>제약 있음</td><td>필요한 방식</td></tr>",
 "<tr><td>SharePoint·OneDrive 연합 검색</td><td>가능(OAuth)</td><td>가능</td></tr><tr><td>Microsoft 365 수집(ingestion)</td><td>불가</td><td>가능(필수 조건)</td></tr><tr><td>로그인 화면</td><td>Google 로그인 → Microsoft로 이동</td><td>Microsoft 로그인으로 바로 이동</td></tr><tr><td>웹앱 주소</td><td>vertexaisearch.cloud.google.com</td><td>auth.cloud.google → vertexaisearch.cloud.google</td></tr><tr><td>Google 쪽 계정 관리</td><td>SCIM 동기화 운영 필요</td><td>없음(관리자 계정만)</td></tr>").replace(
 "<code>google.subject=assertion.preferred_username</code>, <code>google.groups=assertion.groups</code>, <code>google.display_name=assertion.name</code>",
 "<code>google.subject=assertion.email.lowerAscii()</code>, <code>google.groups=assertion.groups</code>, <code>google.display_name=assertion.given_name</code>")
