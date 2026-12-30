# チャット全文(2026-11-29)

- **User** = 質問者、**Claude** = 回答
- 時刻は JST。Claude の回答中の Web 引用マークは除去しています。
- 大きなログ・画像は `attachments/` を参照(本文中に `→ attachments/...` と記載)。

- 公開用に加工した版です。フォルダー名、旧ユーザー名、NAS の製品名を置き換えています。スクリーンショットは含めていません。

---

## 1. 11:20 User — 最初の質問

ローカルのNASのフォルダをWindowsにドライブとしてマウントしているのですが、PCの再起動後に共有が再開できない、という問題が発生しています。原因は何でしょうか？

* 発生している現象

再起動後、以下のように共有ドライブ(Mドライブ)が利用不能になる

```
C:\Users\rabut>net use
新しい接続は記憶されます。


ステータス  ローカル名 リモート名                ネットワーク名

-------------------------------------------------------------------------------
利用不可     M:        \\nas001\Media            Microsoft Windows Network
OK           L:        \\nas001\LocalAreaShared  Microsoft Windows Network
コマンドは正常に終了しました。
```

以下のように、ID/パスワードを打たなくても再共有できる

```
C:\Users\rabut>net use M: /delete
M: が削除されました。


C:\Users\rabut>net use M: \\nas001\Media
コマンドは正常に終了しました。
```

### Claude

Mドライブだけが「利用不可」で、Lドライブは正常、しかも資格情報を入れずに再接続できる。この組み合わせなら、NASやパスワード自体の問題ではありません。**起動時の自動再接続だけが失敗している**と考えられます。考えられる原因を、可能性が高い順に挙げます。

**1. MとLで、記憶されている接続ユーザーが違う(最有力)**

Windowsでは、同じサーバー(nas001)に別々のユーザー名で同時に接続することができません(エラー1219)。

- 例えば、Mは以前ユーザー名を指定して割り当て、Lはユーザー名なしで割り当てた場合が当てはまります。
- その場合、起動時に先にLが接続され、その後Mは別の資格情報で接続しようとして失敗します。
- 手動で `net use M: \\nas001\Media` と打つとLの接続をそのまま使うので、何も入力しなくても成功します。

確認方法: `reg query HKCU\Network\M` と `reg query HKCU\Network\L` を比べ、`UserName` や `ProviderFlags` が違っていればこれが原因。

**2. 起動時にネットワークやNASの準備が間に合っていない**

- ログオン時、ネットワークの準備が整う前に再接続が試され、失敗して「利用不可」になることがある。
- MediaだけNASの別HDDに置いていてスリープしている場合、Mだけタイムアウトすることもある。

確認方法: 再起動後、`net use M: /delete` の前にエクスプローラーでMをダブルクリック、または `dir M:`。

**対処法**

原因1: 両方削除して同じ条件で割り当て直す。

```
net use M: /delete /y
net use L: /delete /y
net use L: \\nas001\LocalAreaShared /persistent:yes
net use M: \\nas001\Media /persistent:yes
```

原因2: 高速スタートアップ無効化、GPO「コンピューターの起動時およびログオン時に常にネットワークを待つ」、タスクスケジューラでログオン時に30秒遅らせて `net use`。

---

## 2. 11:24 User

なるほど。ユーザーが違いますね。明示的にnas001\rabutを指定して再共有すれば現象は発生しなくなりそう

```
C:\Users\rabut>reg query HKCU\Network\M

HKEY_CURRENT_USER\Network\M
    RemotePath    REG_SZ    \\nas001\Media
    UserName    REG_SZ
    ProviderName    REG_SZ    Microsoft Windows Network
    ProviderType    REG_DWORD    0x20000
    ConnectionType    REG_DWORD    0x1
    ConnectFlags    REG_DWORD    0x0
    DeferFlags    REG_DWORD    0x4
    UseOptions    REG_BINARY    446566437C0000000400740000000200030001000100000000000000000000000000000000000000000000000000000000000000000000000000000044000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000008000


C:\Users\rabut>reg query HKCU\Network\L

HKEY_CURRENT_USER\Network\L
    RemotePath    REG_SZ    \\nas001\LocalAreaShared
    UserName    REG_SZ    nas001\rabut
    ProviderName    REG_SZ    Microsoft Windows Network
    ProviderType    REG_DWORD    0x20000
    ConnectionType    REG_DWORD    0x1
    ConnectFlags    REG_DWORD    0x0
    DeferFlags    REG_DWORD    0x1
    UseOptions    REG_BINARY    446566437C0000000400740000000200030001000100000000000000000000000000000000000000000000000000000000000000000000000000000044000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000008000
```

### Claude

その方針で合っています。Lには `nas001\rabut` が記憶されていますが、Mは `UserName` が空です。そのためMは起動時に、Windowsにサインインしているユーザーの資格情報で接続しようとします。これはNAS側のアカウントとは別物なので、接続に失敗します。手動で再接続したときは、すでにある `nas001\rabut` の接続を使うため成功していたわけです。

```
net use M: /delete /y
net use M: \\nas001\Media /user:nas001\rabut /persistent:yes
```

終わったら `reg query HKCU\Network\M` で `UserName` を確認し、再起動して試す。資格情報を毎回聞かれる場合は `cmdkey /add:nas001 /user:nas001\rabut /pass`。

---

## 3. 11:25 User

資格情報がすでに保存されているかを確認するコマンドを教えてください

### Claude

`cmdkey /list` で確認できます。nas001の分だけなら `cmdkey /list:nas001`。保存されていれば「ターゲット: Domain:target=nas001 / 種類: ドメイン パスワード / ユーザー: nas001\rabut」のように表示されます。IPやFQDNで接続したことがあればそちらの名前で保存されていることもあるので、見つからなければ引数なしの `cmdkey /list` で全体を確認。パスワードは表示されません。

---

## 4. 11:26 User

保存されていました。認証のユーザをnas001\rabutに変更すれば大丈夫そうです。後で試してみます

```
C:\Users\rabut>cmdkey /list:nas001

nas001 のために現在保存されている資格情報:

    ターゲット: nas001
    種類: ドメイン パスワード
    ユーザー: (旧ユーザー名)
```

### Claude

一点注意。保存されている資格情報のユーザーは `nas001\rabut` ではなく `(旧ユーザー名)` です。Mは起動時にこの `(旧ユーザー名)` で接続しようとしており、Lは `nas001\rabut` で接続するので、同じサーバーに別ユーザーで接続しようとしてぶつかっている、というのがおそらく今回の仕組み。

```
cmdkey /delete:nas001
cmdkey /add:nas001 /user:nas001\rabut /pass
net use M: /delete /y
net use M: \\nas001\Media /user:nas001\rabut /persistent:yes
```

`(旧ユーザー名)` がNASで今も使っている別アカウントなら、資格情報はそのままでMの割り当て直しだけでOK。

---

## 5. 11:28 User

あ。本当ですね。まあ、試してみます。この辺り、技術的にどういう背景なのかわかりますか？L:ドライブの設定に合わせれば失敗しなくなるとは思うのですが、net useでID/パスワードなしで共有できるのに、起動時のドライブ割り当てが失敗するのは今一つ理由がよくわかりません

### Claude

ポイントは、**SMBの認証は共有フォルダ単位ではなくサーバー単位で行われる**こと。

**SMB接続は2段階**
1. セッション確立(認証):nas001に「誰として接続するか」を認証。ID/パスワードを使うのはここだけ。
2. ツリー接続:確立済みセッションの上で `Media` や `LocalAreaShared` を開く。認証しない。

セッションは1人のWindowsユーザーにつきサーバー1台あたり1本が原則。別ユーザー名で2本目を張ると1219。

**手動の net use が成功する理由**:Lの接続によって nas001\rabut のセッションがすでにあるので、手順2だけで済む。

**起動時に失敗する理由**:セッションがない状態から各ドライブが記憶設定どおり手順1からやる。Lは nas001\rabut、Mは UserName 空なので資格情報マネージャーの `(旧ユーザー名)`(なければサインインユーザー)で認証しようとする。Mが先なら (旧ユーザー名) がNASに拒否され失敗、Lが先なら1219で失敗。

**まとめ**:手動では既存セッションに相乗り、起動時は自分の記憶している資格情報((旧ユーザー名))で一から認証しようとして失敗。MもLと同じ `nas001\rabut` に揃えれば解消するはず。(DeferFlags は非公開の内部フラグなので根拠にしていない)

> ※後の検証で、この説明(資格情報の食い違い)は真因ではなかったことが判明。

---

## 6. 11:30 User

これ、Qiitaの記事できますかね。すでに類似の情報について記載しているページ(Qiitaに限らず)が他にあるか確認できますか？コマンドでは共有できるドライブが、再起動で無効化される、のような現象を調べた場合にアンサーとなる記事を想定しています

### Claude(Web検索)

記事にする価値は十分ある。部品の情報はあるが「片方だけ利用不可」「手動なら資格情報なしで通る」「原因は記憶されたユーザー名の不一致」をつなげて説明しているページは見つからなかった。

- 日本語:Qiita「net useのシステムエラー1219はWorkstationサービス再起動で解決」(エラー発生後の回復手順)/minto.tech 等の網羅型まとめ(タイミング、資格情報未保存など。ドライブごとのユーザー名の違いという観点はなし)
- 英語:Microsoft KB4471218(Windows 10 1809 のバグで Unavailable)/Microsoft「cannot connect to network share」(1219 は by design、IPで回避)/NetApp KB(同じ TCP ストリーム上で複数の認証情報→1219)/Samba ML「Windows Drive Mapping Using Other Credentials & w/Persistence Fails on Reboot But Manually Mapping Works」(メカニズム説明なし)/NETGEAR フォーラム等

差別化ポイント:症状の組み合わせをタイトルに、`reg query HKCU\Network\<drive>` の UserName 比較、`cmdkey /list`、セッションとツリー接続の2段階での説明。公開は修正後に再起動で直ったことを確認してから。

---

## 7. 11:33 User

了解です。具体的な復旧の話に戻るのですが、資格情報って削除した方がよいですか？多分(旧ユーザー名)ではなくrabutが正しいと思っています

### Claude

`nas001\rabut` が正しいなら削除して登録し直すのがおすすめ。古い `(旧ユーザー名)` を残すと、ユーザー名を指定しない接続のたびにそれが使われる。

```
cmdkey /delete:nas001
cmdkey /add:nas001 /user:nas001\rabut /pass
net use M: /delete /y
net use M: \\nas001\Media /user:nas001\rabut /persistent:yes
```

作業前に、NAS管理画面のユーザー一覧に `(旧ユーザー名)` が存在しないか確認(他用途で使っていると接続できなくなる)。

---

## 8. 11:45 User

想定される機序について、いったん整理してください。今回の現象の発生に資格情報が保存されていたことは、本現象発生に必須の前提だと思いますか？わからなければわからないと答えてもらってよいです

### Claude

**確度が高い部分**
1. SMBの認証はサーバー単位のセッション、共有はその上に乗る。同一サーバーに別ユーザーで2本目は張れない(1219)。
2. Lは `nas001\rabut` で起動時に接続。
3. Mは UserName 空なので「nas001\rabut 以外の何か」で認証しようとして失敗。
4. 手動の `net use M:` はLのセッションに相乗りするので成功。

**推定の部分**:「何か」が (旧ユーザー名) かは未確認。失敗の種類(認証拒否か1219か)も不明。

**資格情報の保存は必須の前提か**:必須ではない可能性が高い(断定不可)。保存がなければサインインユーザー(PC側rabut)で試みる。Microsoftアカウントやパスワード不一致なら失敗するので現象は起きる。一致していれば成功するかもしれないが、`PC名\rabut` と `nas001\rabut` を同一視するかは不明。本質は「Mの起動時の接続ユーザーがLと一致しない」こと。

**説明できていない点**:nas001宛ての保存資格情報が (旧ユーザー名) だけなのに、Lは起動時に nas001\rabut のパスワードをどこから得ているのか。

**確かめる方法**:再起動後に何も触らず `dir M:` でエラー番号(1219 / 1326)を確認/`cmdkey /delete:nas001` だけして再起動/イベントビューアー SMBClient ログ。

---

## 9. 11:54 User

dir M:に明確なエラーが返ってこないですね。何か引数等で、エラーの詳細を得る方法はありますか？

```
C:\Users\rabut>dir M:
指定されたパスが見つかりません。
```

### Claude

「指定されたパスが見つかりません」はMが今は実体のない状態という意味で、`dir` は再接続を試みない。

**1. SMBクライアントのイベントログ(おすすめ)**

```powershell
Get-WinEvent -LogName Microsoft-Windows-SMBClient/Security -MaxEvents 30 | Format-List TimeCreated, Id, Message
Get-WinEvent -LogName Microsoft-Windows-SMBClient/Connectivity -MaxEvents 30 | Format-List TimeCreated, Id, Message
```

`0xC000006D`(STATUS_LOGON_FAILURE)=認証拒否、`0xC00000C3`(STATUS_NETWORK_CREDENTIAL_CONFLICT)=1219相当。

**2. エクスプローラーでMをダブルクリック**:今の状態での再試行(起動時と同条件ではない)。エラー番号は `net helpmsg 1219` で説明表示。

---

## 10. 12:01 User

イベントログを拾ってみましたが、明確なステータスエラーは出ていないように見えます。192.168.50.11がnas001です。

```
PS C:\Windows\System32> Get-WinEvent -LogName Microsoft-Windows-SMBClient/Security -MaxEvents 30 | Format-List TimeCreated, Id, Message

TimeCreated : 2026/11/29 11:55:10
Id          : 31017
Message     : 安全でないゲスト ログオンを拒否しました。

              ユーザー名:
              サーバー名: \192.168.50.11

              ガイダンス:
              このイベントは、サーバーがユーザーを未認証のゲストとしてログオンさせようとした結果、クライアントによって
              拒否されたことを示します。ゲスト ログオンでは、署名と暗号化などの標準のセキュリティ機能はサポートされませ
              ん。このため、ゲスト ログオンは、重要なデータをネットワーク上に漏えいさせる可能性のある man-in-the-middle
               攻撃に対して脆弱です。Windows では、ゲスト ログオンは既定で無効になっています。Microsoft では、安全でな
              いゲスト ログオンを有効にすることは推奨していません。


PS C:\Windows\System32> Get-WinEvent -LogName Microsoft-Windows-SMBClient/Connectivity -MaxEvents 30 | Format-List TimeCreated, Id, Message

TimeCreated : 2026/11/29 11:55:10
Id          : 30830
Message     : SMB リダイレクターは次のパラメーターで開始された接続を選択しました:

              Server name: 192.168.50.11
              Server socket address: 192.168.50.11:445
              Client socket address:
              Connection ID:
              Client certificate thumbprint:
              Transport: TCPIP
              Instance Name: \Device\LanmanRedirector
              Port Origin: The port was selected from the global registry settings.

TimeCreated : 2026/11/29 11:55:10
Id          : 30833
Message     : 共有への初期接続が確立されました。

              共有名: \nas001\LocalAreaShared
              サーバー アドレス: 192.168.50.11:445
              セッション ID: 0x7D450531
              ツリー ID: 0x4F63ED86
              トランスポートの種類: TCPIP
              使用された署名: false
              使用された暗号化: false
              要求された圧縮: false
              ブロックされたNTLM: false

TimeCreated : 2026/11/29 11:55:09
Id          : 30830
Message     : SMB リダイレクターは次のパラメーターで開始された接続を選択しました:

              Server name: nas001
              Server socket address: 192.168.50.11:445
              (以下同様)

TimeCreated : 2026/11/29 11:54:54
Id          : 30804
Message     : ネットワーク接続が切断されました。

              インスタンス名: \Device\LanmanRedirector
              サーバー名: \192.168.50.11
              サーバー アドレス: 192.168.50.11:445
              接続の種類: TCPIP
              InterfaceId: 23
              (ガイダンス省略)

TimeCreated : 2026/11/29 11:54:45
Id          : 30830
Message     : SMB リダイレクターは次のパラメーターで開始された接続を選択しました:
              Server name: 192.168.50.11 (以下同様)

TimeCreated : 2026/11/29 11:54:19
Id          : 30830
Message     : SMB リダイレクターは次のパラメーターで開始された接続を選択しました:
              Server name: 192.168.50.11 (以下同様)
```

### Claude

**1. 31017(安全でないゲスト ログオンを拒否)**:NASの多くは未知ユーザーをゲストに落とす設定(Samba `map to guest = Bad User`)で、Windowsはゲストを既定で拒否。この組み合わせだと失敗は「ゲスト拒否」の形になる。ただしこのイベントはサーバー名がIP、ユーザー名が空なので、IPでNASにアクセスしている別の何かのもの。11:54〜55のIP宛て接続も同じ相手と思われる。

**2. Mediaへの接続を試みた記録がない**:ログが直近だけで起動直後が含まれていない、または起動時にMは実際には接続を試みず「利用不可」の印だけ付いた、のどちらか。

**次の確認**:
A. `Get-SmbConnection | Format-List ServerName, ShareName, UserName, Credential, Dialect`
B. Mをダブルクリックしてすぐ `Get-WinEvent ... -MaxEvents 10`

---

## 11. 12:08 User

A. 何も返ってこないですね

```
PS C:\Windows\System32> Get-SmbConnection | Format-List ServerName, ShareName, UserName, Credential, Dialect
PS C:\Windows\System32>
```

B. M:ドライブのダブルクリックはエラーなくドライブが開きました。イベントは以下の通りです。

```
TimeCreated : 2026/11/29 12:06:38  Id 30833  共有への初期接続が確立されました。 共有名: \nas001\LocalAreaShared  セッション ID: 0x973DECC2  ツリー ID: 0xFFF576FD
TimeCreated : 2026/11/29 12:05:05  Id 30833  共有への初期接続が確立されました。 共有名: \nas001\Media             セッション ID: 0x973DECC2  ツリー ID: 0x70907E2D
TimeCreated : 2026/11/29 12:05:05  Id 30833  共有への初期接続が確立されました。 共有名: \nas001\IPC$              セッション ID: 0x973DECC2  ツリー ID: 0x95176F0F
TimeCreated : 2026/11/29 12:05:05  Id 30830  SMB リダイレクターは次のパラメーターで開始された接続を選択しました: Server name: nas001
```
(各イベントの共通項目:サーバー アドレス 192.168.50.11:445、TCPIP、署名 false、暗号化 false、圧縮 false、ブロックされたNTLM false)

### Claude

**A**:管理者として実行したPowerShellなので、UACの仕組み上、通常ユーザーのSMB接続が見えないと推測。通常のPowerShellで再実行を依頼。

> ※後で誤りと判明:管理者でも見えた。何も出なかったのはセッションがアイドルで切れていたため。

**B**:12:05:05 に新しいセッション 0x973DECC2 が張られ IPC$ → Media の順に接続、12:06:38 にLが同じセッションに乗った。**Lの既存セッションがない状態でMが自分の設定だけで認証に成功**し、後からLも相乗りできている → 「Mは記憶ユーザーが違うので起動時に認証で失敗」説とは合わない。**資格情報の食い違い説はかなり弱まった。**

**修正した見立て**:起動時の自動復元の時点で(ネットワーク/NASの準備不足等で)接続できず「利用不可」の印が付く → `dir` では再接続されず、エクスプローラーでアクセスしたときに初めて再接続。未解明:なぜLは「OK」か、DeferFlags の違い。

**次の再起動で**:設定は変えずに、`net use` →Mダブルクリック→起動以降のログ:

```powershell
Get-WinEvent -FilterHashtable @{LogName='Microsoft-Windows-SMBClient/Connectivity'; StartTime=(Get-Date).AddMinutes(-15)} | Format-List TimeCreated, Id, Message
Get-SmbConnection | Format-List ServerName, ShareName, UserName, Credential
```

---

## 12. 12:17 User(再起動後)

1. 以下の通り

```
C:\Users\rabut>net use
ステータス  ローカル名 リモート名                ネットワーク名
-------------------------------------------------------------------------------
利用不可     M:        \\nas001\Media            Microsoft Windows Network
OK           L:        \\nas001\LocalAreaShared  Microsoft Windows Network
```

2. 普通に開く
3. 特権じゃないとエラーになりますね

```
PS C:\Users\rabut> Get-WinEvent -FilterHashtable @{LogName='Microsoft-Windows-SMBClient/Connectivity'; StartTime=(Get-Date).AddMinutes(-15)} | Format-List TimeCreated, Id, Message > D:\result1.log
Get-WinEvent: 指定された選択条件に一致するイベントが見つかりませんでした。
PS C:\Users\rabut> Get-SmbConnection | Format-List ServerName, ShareName, UserName, Credential > D:\result2.log
Get-SmbConnection: アクセスが拒否されました。
```

特権で取ったログは添付します。
→ `smbclient_connectivity_1st_reboot.log`, `get-smbconnection.log`

result2 の内容:

```
ServerName : nas001
ShareName  : Media
UserName   : PC001\rabut
Credential : nas001\rabut
```

### Claude

管理者でも `Get-SmbConnection` は見えていたので、前回の「管理者だと見えない」は誤りでした(訂正)。

**起動時のタイムライン(result1)**

| 時刻 | イベント | 内容 |
|---|---|---|
| 12:10:35〜42 | 30811/30813 | シャットダウン(インターフェース削除) |
| 12:11:25 | 30810 | 起動。インターフェースが次々追加 |
| 12:11:30 | 30810 | Wi-Fi のインターフェース追加 |
| **12:11:30** | **30800** | **サーバー名を解決できませんでした: nas001** |
| **12:11:35** | **30800** | **同上** |
| 12:11:40〜43 | 30811/30810 | Wi-Fi がいったん削除→再追加(不安定) |
| 12:11:45 | 30833 | **Lだけ**接続成功 |
| 12:11:50 | 30805→30806 | Lのセッションが切れてすぐ再確立 |
| 12:12:45〜49 | 30833 | 手動操作で L → Media の順に同セッションで接続 |

**分かったこと**:起動時の失敗は認証より前の名前解決の段階。認証は nas001\rabut で通っている(ただしLへの相乗り)。(旧ユーザー名) が使われた形跡はない。

**未解明**:名前解決失敗は2回(MとL分?)、その後Lだけ12:11:45に再接続、Mは再試行の形跡すらない。残る違いは UserName と DeferFlags。

**次の一手**:Mを `/user:nas001\rabut` で割り当て直し DeferFlags が 0x1 になるか確認して再起動。直らなければ hosts に `192.168.50.11 nas001` / GPO「ネットワークを常に待つ」。

**補足**:12:12台から約25秒ごとに `192.168.50.11` へIP指定で接続→切断を繰り返す何かがいる(31017もおそらくこれ)。

---

## 13. 12:18 User

名前解決が原因だと判断した理由を教えてください

### Claude

結論:「起動直後の接続失敗のきっかけは名前解決」までは言えるが、「Mだけ復活しない理由」の説明にはなっていない(前回は言い過ぎ)。

**根拠**:失敗のタイミング(Wi-Fi 追加直後の30800のみ)/ほかの種類の失敗の記録なし/解決できるようになった後は成功している。

**弱い点**:30800 に共有名がない(2回=MとLは推測)/Lも同条件で失敗したはずなのに復活している/Securityログの起動時分を未確認。

**確度を上げるには**:

```powershell
Get-WinEvent -FilterHashtable @{LogName='Microsoft-Windows-SMBClient/Security'; StartTime='2026/11/29 12:11:00'; EndTime='2026/11/29 12:13:00'} | Format-List TimeCreated, Id, Message
```

hosts に `192.168.50.11 nas001` を書いて再起動する実験も有効。

---

## 14. 12:21 User

とりあえず、securityのログは貼ります。hostsにはすでに以下の行があります。
`192.168.50.11	nas001`
→ `smbclient_security.log`(12:12:31 の 31017 のみ。サーバー名 `\192.168.50.11`、ユーザー名空)

### Claude

**Security ログ**:起動前後の nas001 宛ての認証失敗はなし。31017 は25秒ごとのIP宛て接続の1回と時刻一致 → **起動時に認証で失敗した線は消えた**。

**hosts:解釈を修正**:hosts に記載済みなら30800はDNSの問題ではない。エラー文「インデックス内には指定されたキーに一致するものがありませんでした」は、**接続に使えるネットワークインターフェースがまだない**状態と見るほうが自然(直後に Wi-Fi が削除・再追加)。→ 起動時の失敗のきっかけは「**Wi-Fi がまだつながっていない段階で接続を試みた**」と言い換える。

**残る疑問:なぜLだけ12:11:45に再接続されるのか**
- A. 何かがLにアクセスして再接続を起こしている(クイックアクセスのピン留め、L上のファイルを開くアプリ等)
- B. 割り当て方の違い(UserName / DeferFlags)で再試行の扱いが変わる

Aは再起動不要なので先に確認を推奨。Aが当たりなら、Mの「利用不可」は実害がほとんどない。

**補足**:25秒ごとのIP宛て接続(ゲスト拒否)。資格情報は `nas001` という名前で保存されているのでIP宛てには使われず、ゲストに落ちている。NASユーティリティ等が候補。

---

## 15. 12:23 User

補足に書いてもらった内容の詳細をください。とりあえずログの全文でよいです

### Claude

IP宛ての接続に関するイベントを3つのログから時系列で抜粋(全文は `attachments/` の各ログ参照):

- 11:54:19 / 11:54:45 30830(Server name: 192.168.50.11)、11:54:54 30804 切断(InterfaceId 23)、11:55:10 30830 + 31017 ゲスト拒否
- 12:12:31 30830 + 31017、12:12:56 / 12:13:21 / 12:13:47 30830、12:13:56 30804、12:14:12 / 12:14:37 30830、12:14:47 30804、12:15:02 / 12:15:28 30830、12:15:37 30804、12:15:53 30830(InterfaceId 24)

**読み取れること**:約25秒間隔(プログラムの定期アクセス)/31017 は2回だけ(失敗をキャッシュしている?未確認)/再起動直後から始まる(ログオン時に自動起動するもの)/ユーザー名が空(資格情報なし→ゲスト→拒否)。

**発生元の探し方**:`Get-NetTCPConnection -RemoteAddress 192.168.50.11 -RemotePort 445 | Select-Object LocalPort, State, OwningProcess`(ただし SMB はカーネル System PID 4 が張るので出ない可能性大)。スタートアップアプリを1つずつ止めて確認するのが早い。

---

## 16. 12:35 User

一回補足の話は置いておきます。M:が有効にならない話に戻りますが、取り急ぎ、以下のAについては心当たりがありません。一応、スタートメニューのハードコピーを貼ります
→ `attachments/01_startmenu.png`

### Claude

確認したかった「クイックアクセス」はエクスプローラー側の機能。次を確認依頼:
- エクスプローラーの「ホーム」:クイックアクセスのピン留め、最近使用した項目、お気に入りにL上の項目がないか
- スタートアップ:タスクマネージャー「スタートアップ アプリ」、`shell:startup`

なければBの実験へ:

```
net use M: /delete /y
net use M: \\nas001\Media /user:nas001\rabut /persistent:yes
reg query HKCU\Network\M
```

また、スタートメニューの「最近使用」に hosts が「6分前」と出ているが、hosts の行は12:11の再起動前からあったか確認依頼。

---

## 17. 12:39 User

エクスプローラーの方も確認しましたが、なさそうです。一応、ハードコピーをつけておきます。Bに行きます？
→ `attachments/02_explorer_home_quickaccess.png`, `03_taskmanager_startup_apps.png`, `04_startup_folder.png`

### Claude

スタートアップアプリに **NASユーティリティ.exe**(NASメーカーのNAS用ユーティリティ)が有効、エクスプローラー左側にも「NAS製品 → ローカル → nas001」。このソフトが起動時に共有をドライブ割り当てする機能を持っていたと記憶している(要確認)。そうなら「Lだけ復活」と「25秒ごとのIP接続」がまとめて説明できるかも。NASユーティリティ のドライブ割り当て設定の確認を依頼。

> ※次のやり取りで、記憶違い(ドライブ割り当て機能はない)と判明。

---

## 18. 12:42 User

NASユーティリティにローカルの端末へのドライブ割り当ての機能なんてありましたっけ？サーバ側の管理の機能しか持っていなくないですか？どの画面からかくにんできるか分かります

### Claude(Web確認)

ご指摘のとおりで記憶違い。NASユーティリティ のヘルプにあるのは、NAS製品 を探して共有を開く機能、リモート同期、NASからの通知の受信。ドライブ割り当てはWindows標準の「ネットワークドライブの割り当て」で行う手順。

関係しうる機能:
1. **リモート同期**:共有フォルダー/サブフォルダーを右クリックして同期フォルダーに追加。LocalAreaShared が対象ならLだけ復活のきっかけになり得る。確認場所:NASユーティリティ →［ローカル］→［nas001］→ 共有一覧。
2. **NASからの通知**:常駐してNASと通信。Lの復活とは関係薄いが、25秒ごとのIP接続の発生元候補。

---

## 19. 12:46 User

リモート同期の設定とはどこのことですか？ローカルのNAS製品を開いていった先の画面と管理画面のハードコピーは添付します
→ `attachments/05_network_nas001_context_menu.png`, `06_nas_admin_top.png`

### Claude

1枚目はWindows標準の「ネットワーク → nas001」なのでリモート同期のメニューは出ない。確認場所はエクスプローラー左側の［NAS製品］→［ローカル］→［nas001］→ 共有を右クリック。2枚目のNAS管理画面は本体側の設定なのでそこにはない。リモート同期は明示的に設定する機能なので、心当たりがなければまず設定されていない。(型番省略) の対応も未確認。何もなければBに進むのがよい。

---

## 20. 12:49 User

名前がローカル同期ですが、これですか？
→ `attachments/07_nas_utility_local_sync_job.png`, `08_..._detail.png`, `09_..._log.png`

(ログ表示:「NASユーティリティ同期サービスを開始しました」「ジョブ設定の読み込みに成功しました。(ジョブ数:0)」が 12:11:25 等に記録)

### Claude

確認したかった「同期でNASにアクセスする機能」はこれで見られる。**ジョブは1件も登録されていない**(ジョブ数:0)。同期サービスは12:11:25に起動しているがジョブがないので LocalAreaShared にはアクセスしない → **NASユーティリティ がLを復活させている線は消えた**。Bへ:

```
net use M: /delete /y
net use M: \\nas001\Media /user:nas001\rabut /persistent:yes
reg query HKCU\Network\M
```

UserName が nas001\rabut、DeferFlags が 0x1 になっているか確認→再起動→何も開かずに `net use`。

---

## 21. 12:51 User(B 実施・再起動前)

```
C:\Users\rabut>net use
OK           M:        \\nas001\Media            Microsoft Windows Network
OK           L:        \\nas001\LocalAreaShared  Microsoft Windows Network

C:\Users\rabut>net use M: /delete /y
M: が削除されました。

C:\Users\rabut>net use M: \\nas001\Media /user:nas001\rabut /persistent:yes
コマンドは正常に終了しました。

C:\Users\rabut>reg query HKCU\Network\M

HKEY_CURRENT_USER\Network\M
    RemotePath    REG_SZ    \\nas001\Media
    UserName    REG_SZ    nas001\rabut
    ProviderName    REG_SZ    Microsoft Windows Network
    ProviderType    REG_DWORD    0x20000
    ConnectionType    REG_DWORD    0x1
    ConnectFlags    REG_DWORD    0x0
    UseOptions    REG_BINARY    446566437C...(Lと同一)

C:\Users\rabut>net use
OK           M:        \\nas001\Media            Microsoft Windows Network
OK           L:        \\nas001\LocalAreaShared  Microsoft Windows Network
```

### Claude

今回の reg query には **DeferFlags の値そのものがない**(Lは0x1、以前のMは0x4)。ログオフ/シャットダウン時に書き込まれるのかもしれない。再起動後に `reg query` M/L も依頼。

## 22. 12:53 User

再起動前の L の reg query(UserName nas001\rabut、DeferFlags 0x1、ほかMと同一)。

### Claude

再起動前の時点で、Lは DeferFlags 0x1 あり、Mは DeferFlags なし。ほかの値は完全一致。

---

## 23. 12:56 User(再起動後)

ユーザを変えても再発しますね。。。

```
利用不可     M:        \\nas001\Media            Microsoft Windows Network
OK           L:        \\nas001\LocalAreaShared  Microsoft Windows Network
```

reg query M:UserName nas001\rabut、DeferFlags なし/L:UserName nas001\rabut、DeferFlags 0x1(ほか一致)

### Claude

- **UserName の違いは原因ではなかった**(揃えても再発)。
- **レジストリで残る違いは DeferFlags だけ**(再起動をまたいでもMには書き込まれない)。

次の実験:

```
reg export HKCU\Network %USERPROFILE%\network-backup.reg
reg add HKCU\Network\M /v DeferFlags /t REG_DWORD /d 1 /f
reg query HKCU\Network\M
```

Mが OK → DeferFlags が再接続を左右/利用不可のまま → Windows側の設定ではなく、共有ごとの違いか復元の順序。戻すときは `reg delete HKCU\Network\M /v DeferFlags /f`。実用策として、ログオン時30秒遅延で `net use M: \\nas001\Media` を実行するタスク。

## 24. 13:00 User(実施・再起動前)

```
C:\Windows\System32>reg export HKCU\Network  D:\network-backup.reg
この操作を正しく終了しました。
C:\Windows\System32>reg add HKCU\Network\M /v DeferFlags /t REG_DWORD /d 1 /f
この操作を正しく終了しました。
C:\Windows\System32>reg query HKCU\Network\M
    ...(UserName nas001\rabut)
    DeferFlags    REG_DWORD    0x1
```

## 25. 13:03 User(再起動後)

ダメっすね。。。

```
利用不可     M:        \\nas001\Media            Microsoft Windows Network
OK           L:        \\nas001\LocalAreaShared  Microsoft Windows Network
```

reg query:M と L が完全一致(DeferFlags 0x1 含む)

### Claude

**Windows側のレジストリ設定には原因がない**ことがはっきりした。

残る候補:
1. **復元の順番**(たまたまLが先頭?)
2. **共有そのものの違い**(NAS側の Media と LocalAreaShared の設定)

次の実験:Mediaを L より前の K: に割り当てて再起動。

```
net use M: /delete /y
net use K: \\nas001\Media /user:nas001\rabut /persistent:yes
```

| 結果 | 意味 |
|---|---|
| K OK、L 利用不可 | 順番が原因 |
| K 利用不可、L OK | 共有側が原因 |
| 両方 OK | 組み合わせ |

## 26. 13:05 User(実施・再起動前)

```
net use M: /delete /y → M: が削除されました。
net use K: \\nas001\Media /user:nas001\rabut /persistent:yes → コマンドは正常に終了しました。
reg query HKCU\Network\K → UserName nas001\rabut、DeferFlags なし
```

### Claude

K には DeferFlags がないが、前回揃えても変わらなかったので気にしなくてよい。再起動後 `net use` と、管理者で:

```powershell
Get-WinEvent -FilterHashtable @{LogName='Microsoft-Windows-SMBClient/Connectivity'; StartTime=(Get-Date).AddMinutes(-10); Id=30800,30833,30808} | Format-List TimeCreated, Id, Message
```

---

## 27. 13:09 User(再起動後)

ドライブ文字列の順番は関係ないようです。Powershellの結果は添付します。これは、サーバ―ですかね。。。
→ `smbclient_connectivity_k_drive.log`

```
利用不可     K:        \\nas001\Media            Microsoft Windows Network
OK           L:        \\nas001\LocalAreaShared  Microsoft Windows Network
```

### Claude

順番は関係なかった。ただし状況ははっきりした。サーバー側の問題ではなさそう。

**起動時のパターン(13:01 も 13:07 も同じ)**
1. nas001 の名前解決に2回失敗(30800 × 2、13:07:18 / 13:07:23)。Wi-Fi 未接続の時間帯
2. 約10秒後、**LocalAreaShared だけ**に初期接続(13:07:33)
3. **Media にはその後一度も接続が試みられていない**

**サーバー側ではないと考える理由**:SMB接続は必ずクライアントから始まる。NAS側の Media に問題があるなら「接続を試みて失敗した記録」が残るはず。実際には試み自体がない → 違いは「**起動後に誰かがつなぎに行くかどうか**」。

**見立て**:**Mが異常なのではなく、Lが「誰かに触られている」だけ**。Windowsは起動時の復元に失敗したドライブを自分からは再試行せず、アクセスがあった時点で再接続する。

**犯人の特定**:Process Monitor のブートログ([Options]→[Enable Boot Logging]→再起動→保存→Path で `\\nas001\LocalAreaShared` / `L:\` をフィルター)。候補:ファイル履歴/バックアップの保存先、フォトアプリのフォルダー、ライブラリ、Windows Search のインデックス、壁紙スライドショー。

**実用上の結論**:起動後にMにも誰かが触るようにする = ログオン時遅延タスク。

---

## 28. 13:13 User

Process Monitorの起動方法を教えてください。また、起動後にM:を触る、というのは具体的にはどのような方法でしょうか。dir M:が失敗する以上、基本的なコマンドは大体ダメだと思っています

### Claude

**Process Monitor**:Microsoft公式(Sysinternals)から ZIP、または `winget install Microsoft.Sysinternals.ProcessMonitor`。`Procmon64.exe` を管理者で実行→[Options]→[Enable Boot Logging]→再起動→再度起動して保存→[Filter]で Path begins with `\\nas001\LocalAreaShared`、`L:\`。ブートログは数GBになることがあるので空き容量注意。

**「Mに触る」**:ご指摘のとおり、利用不可のドライブ文字は実体がないので `dir M:` では再接続されない(前回の「触る」は不正確)。確実なのは「削除して割り当て直す」をログオン後に自動実行すること。

```bat
@echo off
net use M: /delete /y >nul 2>&1
net use M: \\nas001\Media /user:nas001\rabut /persistent:yes
```

タスクスケジューラ:「タスクの作成」、全般「ユーザーがログオンしているときのみ実行する」・「最上位の特権で実行する」はオフ、トリガー「ログオン時」・ユーザー rabut・遅延30秒、操作「プログラムの開始」でバッチ。

注意:管理者権限で実行しない(管理者で割り当てたドライブは通常のエクスプローラーから見えない)/資格情報マネージャーを先に `nas001\rabut` に直す(`/user:` のパスワードを拾えずタスクが止まるのを防ぐ)。今は K: なので先に `net use K: /delete /y`。

## 29. 13:17 User

winget install Microsoft.Sysinternals.ProcessMonitorで入れた場合はどこから起動できますか？

### Claude

ポータブル版扱いでスタートメニューには登録されないことが多い。新しく管理者ターミナルを開いて `procmon` または `procmon64`。見つからなければ `where procmon*`、本体は `%LOCALAPPDATA%\Microsoft\WinGet\Packages\` 配下。

## 30. 13:45 User

ProcessMonitorでフィルタした結果をエクスポートする方法はありますか？

### Claude

[File]→[Save...]→「Events displayed using current filter」→ Format(CSV / XML / PML)→保存。集計だけなら [Tools]→[Count Occurrences...] で Column に「Process Name」→[Count]。

---

## 31. 13:54 User

確かに、LocalAreaSharedだけ、何かアクセスがありますね。これから何が見ているか判断できます？
→ `procmon_LocalAreaShared.csv`(1.1MB)、`procmon_log2_L.csv` / `procmon_log3_Media.csv` / `procmon_log4_M.csv`(いずれも 0 バイト)

### Claude(CSV を集計)

**犯人は「オフライン ファイル」機能。**

| プロセス | 件数 | 最初のアクセス | 内容 |
|---|---|---|---|
| svchost.exe (PID 4792) | 5,049 | 13:21:28 | `CSC_FSCTL_OPERATION_QUERY_HANDLE` などで Folder-A・Folder-B・Folder-C を繰り返し走査 |
| mobsync.exe | 27 | 13:22:08 | 共有のルートを確認 |
| winlogon.exe | 2 | 13:21:09 | ログオン時の問い合わせ(1回) |
| OneDrive / Explorer など | 各4 | 13:24以降 | Desktop.ini と AutoRun.inf の確認だけ |

(操作内訳:svchost は FileSystemControl 1,997 / QueryDirectory 1,375 / CreateFile 842 / CloseFile 832。最初のイベントは 13:21:09 winlogon の QueryRemoteProtocolInformation → NOT IMPLEMENTED)

決め手:**CSC_FSCTL**(CSC = Client Side Caching = オフライン ファイルの内部名。svchost 4792 は CscService と考えられる)、**mobsync.exe**(同期センター)。他3ファイルは0バイト=Media にアクセスするプロセスはひとつもない。

**謎がつながる**:
1. 起動時、Wi-Fi 未接続の間に M も L も復元失敗(30800 × 2)
2. LocalAreaShared 内の Folder-A 等が「**常にオフラインで使用する**」なので、ログオン後にオフライン ファイルのサービスが同期のためにアクセス→Lが接続されて「OK」
3. Media は対象外なので誰もアクセスせず「利用不可」のまま

ユーザー名、DeferFlags、ドライブ文字の順番がすべて無関係だった理由も説明がつく。

確認方法:コントロールパネル →「同期センター」→「オフライン ファイルの管理」→「オフライン ファイルの表示」、または Folder-A 右クリックで「常にオフラインで使用する」のチェック。winlogon のアクセスがLにだけある理由は未解明。

---

## 32. 14:01 User

ありました。。。とりあえず、オフラインファイルは解除したいのですが、どうしたらよいですか？ひとつひとつ、オフラインで使用するのチェックを外していくしかないですか？
→ `attachments/10_offline_files_folder_L.png`, `11_Folder-A_always_offline_checked.png`

### Claude

**方法1:機能ごと無効化(おすすめ)**
1. 同期センターで［すべて同期］、「競合」がないことを確認(未同期の変更が失われる恐れ)
2. 「オフライン ファイルの管理」→［全般］→［オフライン ファイルを無効にする］
3. 再起動
キャッシュも消すなら(同期確認後に):

```
reg add HKLM\SYSTEM\CurrentControlSet\Services\CSC\Parameters /v FormatDatabase /t REG_DWORD /d 1 /f
```

**方法2**:同期アイコン付き項目をまとめて選択→右クリック→「常にオフラインで使用する」のチェックを外す。

**注意**:解除すると、Lも起動時にMと同じく「利用不可」になるはず。バッチはMとL両方を割り当て直す形に:

```bat
@echo off
net use M: /delete /y >nul 2>&1
net use L: /delete /y >nul 2>&1
net use M: \\nas001\Media /user:nas001\rabut /persistent:yes
net use L: \\nas001\LocalAreaShared /user:nas001\rabut /persistent:yes
```

## 33. 14:04 User

オフラインファイルを機能ごと無効化します。ただ、そのための再起動の前にProcess Monitorのboot loggingを無効化した方がいいですよね？

### Claude

ブートログは「次の1回の起動だけ」記録し、保存時点で自動解除されるので、おそらく解除済み。念のため [Options] の「Enable Boot Logging」にチェックがないことを確認。結果確認は `net use` で十分。

## 34. 14:05 User

OKです。チェックはついていませんでした。取り急ぎオフラインファイルを無効化して再起動します。

## 35. 14:07 User(オフライン ファイル無効化後の再起動)

OKです。想定通りの挙動になりました

```
C:\Users\rabut>net use
新しい接続は記憶されます。

ステータス  ローカル名 リモート名                ネットワーク名
-------------------------------------------------------------------------------
利用不可     L:        \\nas001\LocalAreaShared  Microsoft Windows Network
利用不可     M:        \\nas001\Media            Microsoft Windows Network
コマンドは正常に終了しました。
```

### Claude

原因確定。

- 起動直後は Wi-Fi 未接続のため、記憶しているネットワークドライブの復元は**MもLも失敗**していた
- Windowsは失敗したドライブを自分からは再試行しない
- Lだけは、オフライン ファイルの同期サービスがログオン後にアクセスしていたので「OK」になっていた
- オフライン ファイルを無効にしたら、Lも「利用不可」になった

ユーザー名、DeferFlags、ドライブ文字の順番、NAS側の設定はいずれも無関係。残りはバッチ(M/L両方)のタスク登録と、資格情報マネージャーの入れ替え:

```
cmdkey /delete:nas001
cmdkey /add:nas001 /user:nas001\rabut /pass
```

---

## 36. 14:10 User

ちなみに、共有ドライブを使いたいがWifiがつながる前に評価されてしまって、利用不可になってしまう、というのは一般的に発生しそうです。提示いただいた方法以外に一般的な回避方法が無いか、インターネットの情報を確認してください

### Claude(Web検索)

昔からよくある問題で、回避方法もだいたい決まっている。

1. **ログオン後にスクリプトで再接続(最も一般的)**:Microsoft 公式(KB4471218)の回避策。スクリプトは通常ユーザー権限で実行(管理者だと通常ユーザーから見えない)。スタートアップ項目の方法はログオン時点でネットワークにつながっている端末でしか効かない。フォーラムでも `net use * /delete` → 割り当て直しのバッチが定番。
2. **ネットワーク接続をトリガーにタスク実行**:MS 記事に VPN 接続イベント(ID 20225)トリガーの例。Wi-Fi なら `Microsoft-Windows-NetworkProfile/Operational` ID 10000(未検証)。SSID 接続まで待機・再試行する VBScript 例や、一定間隔で再接続 API を呼ぶ実装例も。
3. **GPO「コンピューターの起動時およびログオン時に常にネットワークを待つ」**:定番だが効果はまちまち(有効にしても再接続されない報告あり)。主にドメイン向け、Pro 以上。
4. **ダブルクリックで接続**:バッファロー公式 FAQ は、ワークグループ環境では OS の仕様で回避方法なし、としている。富士通マニュアルも同様。
5. その他:ログオン画面で少し待つ/有線 LAN/`HKLM\SYSTEM\CurrentControlSet\Control\NetworkProvider\RestoreConnection=0`(エラー通知を止めるだけ)

結論:ログオン後にスクリプト/タスクで割り当て直すのが定番。より確実にするなら Wi-Fi 接続イベントをトリガーに。

---

## 37. 14:32 User

OKです。ログオン時のバッチ実行で正常にOKステータスになることが確認できました。あと、添付の通知を無効化したいのですが、expolorerの通知を全Offするのではなく、この共有の通知だけ無効化する方法はありますか？
→ `attachments/12_reconnect_failed_notification.png`(「ネットワーク ドライブに再接続できませんでした」)

### Claude

特定の共有だけ通知をオフにする設定はないが、**通知の原因の「起動時の自動復元」をこのドライブだけやめる**ことはできる。バッチの `/persistent:yes` を `/persistent:no` に:

```bat
@echo off
net use M: /delete /y >nul 2>&1
net use L: /delete /y >nul 2>&1
net use M: \\nas001\Media /user:nas001\rabut /persistent:no
net use L: \\nas001\LocalAreaShared /user:nas001\rabut /persistent:no
```

記憶されないドライブは起動時の復元対象外 → 失敗しない → 通知も出ない。一度実行すると `HKCU\Network\M`/`L` が消える。トレードオフ:バッチ実行まで(約30秒)MとLはエクスプローラーに表示されない。参考:全体で止めるなら `RestoreConnection=0`(すべてのネットワークドライブに効く)。

## 38. 14:36 User

persistent:noで対応します。あと、タスクスケジューラからバッチを実行するときに、一瞬ディスプレイにコマンドプロンプトが上がるのを防ぐ設定ありませんでしたっけ？

### Claude

使えない方法:「表示しない」チェック(タスク一覧で非表示にするだけ)/「ユーザーがログオンしているかどうかにかかわらず実行する」(別セッションで実行され、ドライブがエクスプローラーから見えない)。

**方法1:conhost の headless モード**:プログラム `conhost.exe`、引数 `--headless cmd.exe /c "C:\Users\rabut\reconnect-m.bat"`(非公式オプション)

**方法2:VBScript 経由**:

```vbs
CreateObject("WScript.Shell").Run """C:\Users\rabut\reconnect-m.bat""", 0, False
```

プログラム `wscript.exe`、引数 `"C:\Users\rabut\reconnect-hidden.vbs"`(VBScript は将来廃止予定)。どちらも「ユーザーがログオンしているときのみ実行する」、「最上位の特権で実行する」はオフ。

## 39. 14:43 User

方法1で対応し、動作確認もOKが取れました。完全解決です。ありがとうございます。
このやり取りをベースにQiitaの記事を作成してみたいのですが、このチャットの全データを記事作成用のリポジトリに渡したいです。何か良い方法はありますか？

### Claude

1. Claude 公式のデータエクスポート(設定 > プライバシー > Export data。アカウント全体、アップロードした元ファイルは含まれない、リンクは24時間で失効)
2. Claude がこのチャットを記事用の資料にまとめて渡す(おすすめ):チャットにファイルとして送る/PCのリポジトリのフォルダーに直接書き込む

## 40. 14:48 User

とりえあえず、2.でこのチャットにファイルとして送ってください

→ 本資料(README.md / transcript.md / attachments/)
