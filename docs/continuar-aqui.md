# Onde paramos e como continuar

Última atualização: 14/12/2026.

Este arquivo tem duas partes:

1. **Onde paramos:** o que já está pronto, o que falta e as decisões tomadas.
2. **Passo a passo no Windows 11:** tudo o que precisa instalar para testar o app em outra máquina.

**Máquinas (21/11/2026):** o Claude Code agora roda no `servidor-fernando` (Ubuntu Server, sem tela), acessado por SSH a partir do notebook. Lá ainda não há Flutter nem Android SDK, e não dá para abrir emulador com janela: os testes visuais são no notebook ou no celular de verdade. O app foi feito até 18/11 num computador Linux com tela; é dele que falam as menções a "Linux" e ao emulador abaixo. A chave de upload não está no servidor.

---

## 1. Onde paramos

### O que já funciona

O app se chama **Palavras Cruzadas** (identificador `com.vileladigit.palavrascruzadas`) e tem dois jogos.

**Palavras cruzadas**

- Grade no estilo americano e teclado próprio.
- Quatro níveis: Leve, Médio, Difícil e Super difícil.
- Dicas de letra e de palavra, botão "Verificar".
- A palavra certa passa sozinha para a próxima.
- Tocar numa letra de outra palavra mostra a dica dela.
- Zoom com dois dedos nas grades grandes.

**Caça-palavras**

- Grades de 8×8 a 12×12, com palavras escondidas nas 8 direções em todos os níveis.
- Para achar uma palavra: arrastar o dedo, ou tocar na primeira e na última letra.
- A dica marca a primeira letra.
- No Super difícil, a lista mostra só as dicas, sem as palavras.

**Comum aos dois jogos**

- Até 5 jogadores no celular, cada um com avatar desenhado ou foto (galeria ou câmera).
- Conteúdo: 64 temas e 3.224 palavras. Crianças só veem temas infantis.
- Pontuação: 1 ponto por letra × nível, bônus de tempo de até +50% e bônus de +20% sem dica. As dicas custam 2 (letra) e 5 (palavra).
- O cronômetro só começa na primeira jogada.
- Salvamento automático. "Desistir" manda o desafio para Pendentes, e de lá dá para continuar ou ver a resposta.
- Desafio do dia, um para cada jogo, com sequência de dias 🔥.
- Oferta para subir de nível depois de 3 desafios seguidos rápidos e sem dica.
- Tela de abertura com caça-palavras animado, tela **Como jogar** (9 páginas), ícone de cruzadas e o logo da Vilela Digit no rodapé.

Para testar: 124 testes automáticos, todos passando (`flutter test` dentro de `app/`).

### O que falta

**Fase 3 (em andamento)**

- [x] Placar da família: ranking entre os jogadores do aparelho, por semana (ou desde o início), jogo, nível e tema. **Escondido no 1.0** (constante `mostrarPlacarFamilia = false` em `tela_placar.dart`); volta com Grupos.
- [x] Recordes pessoais: maior pontuação e melhor tempo por jogo e nível, maior pontuação por tema, e aviso de "Novo recorde!" no resultado. Tela "Recordes" na tela do jogador.
- [x] Conquistas: 13 medalhas locais (primeiro desafio, 10 e 50 desafios, 10 sem dica, 3 e 7 dias seguidos, 10 cruzadas, 10 caça-palavras, 5 desafios do dia, 10 temas, Difícil, Super, 500 pontos). Aviso "Conquista nova" no resultado; tela Conquistas na tela do jogador.
- [x] Botão "Compartilhar resultado" na tela de resultado: abre o compartilhar do Android com um texto (jogo, nível, pontos, tempo, dicas), sem nome nem idade. Botão verde "WhatsApp" (abre o WhatsApp com o texto pronto; sem WhatsApp, abre o link wa.me) e "Outros apps" (compartilhar do Android, plugin `share_plus`). O texto termina com o link da Play Store (`com.vileladigit.palavrascruzadas`), que só funciona depois da publicação (fase 4). Aparece para todos os perfis; a pergunta da especificação sobre esconder em perfis de crianças continua aberta.

**Pendências**

- [x] **04/12/2026: pedido de acesso de produção enviado** (teste fechado cumpriu os 3 requisitos: versão publicada, 12+ testadores, 14 dias). O Google responde por e-mail ao vileladigit@gmail.com, em geral em até 7 dias. Android vitals sem falhas nem ANRs nos 28 dias anteriores.
- [x] **05/12/2026: produção liberada pelo Google.** Versão de produção **2 (1.0.1)** criada (notas em pt-BR) em 7 países: Brasil, Portugal, Angola, Moçambique, Cabo Verde, Guiné-Bissau e Macau (São Tomé e Príncipe e Timor-Leste não existem na lista do Google Play). Lançamento completo, publicação gerenciada desligada: publica sozinha quando o Google aprovar.
- [x] **05/12/2026: primeira revisão rejeitada** pela política de metadados ("promoção na página da loja", descrição completa). Descrições reescritas sem emojis, maiúsculas, "grátis", "sem anúncios" e "ranking"; gráfico de destaque trocou "Sem anúncios" por "Vários jogadores" (`docs/loja/textos-da-loja.md`, `tool/imagens_loja.py`). Reenviado no mesmo dia (5 mudanças: versão, países e página da loja), declaração de IA "Não rotular recursos". Aguardando revisão.
- [x] **14/12/2026: aprovado e publicado.** Palavras Cruzadas no ar na Google Play (versão 2, 1.0.1) nos 7 países: https://play.google.com/store/apps/details?id=com.vileladigit.palavrascruzadas
- [x] **14/12/2026: teste de licença sem a lista "Testadores"** (vale para todos os apps da conta, inclusive o Consumo em Cruzeiros). Daqui em diante, todos pagam a compra de verdade.
- [x] **Classificação 14 anos no Brasil (ClassInd).** Nos outros países é Livre/3 anos. A causa é só "Compras no jogo": pela Portaria MJSP 1.048/2025 (ECA Digital), jogo com compra no app recebe NR14 no Brasil. Isso não é erro do questionário. Só mudaria se o app deixasse de ter compra dentro dele. **Decisão do Fernando (14/12/2026): manter como está** (Premium por compra no app, 14 anos só no Brasil).
- [ ] Depois que o app estiver no ar: desmarcar a lista "Testadores" do Teste de licença; postar o vídeo (`docs/video/`) com o link da loja; guardar `app/simbolos/1.0.1+2-loja/` no Drive.
- [x] Preço do Premium: **R$ 9,90** no Brasil e **€ 2,99** em Portugal (mudado em 04/12/2026); demais países pela conversão do Google. Compra de teste confirmada no celular pelo Fernando.
- [ ] Vídeo explicativo para redes sociais (em andamento em outra sessão, `docs/video/`). Link para postar: https://play.google.com/store/apps/details?id=com.vileladigit.palavrascruzadas (só funciona para o público depois da produção).
- [ ] Outros idiomas: ficam para a versão 1.1. Diferente do Consumo em Cruzeiros, aqui cada idioma precisa de um banco de palavras próprio (64 temas, 3.224 palavras e cerca de 9.700 dicas em português), além da interface.
- [ ] **Versão 1.0.1+2 pronta, ainda NÃO enviada** (23/11/2026). Muda só o contato: fernando.vilela@vileladigit.com.br e site vileladigit.com.br (tela Sobre, política e termos). O Fernando decidiu enviar só depois que o teste fechado terminar e o Google aprovar a produção. Antes de enviar, gerar o pacote de novo com `tool/pacote.sh loja`, porque o `app/build` não fica guardado. O contato da página da loja na Play Console já foi trocado e publicado; o cadastro da conta continua com vileladigit@gmail.com.
- [x] 18/11/2026 (teste no S25 Ultra): barra do Android não tampa mais o app; sons e vibração no fim do jogo; Ranking pessoal na primeira tela; nível Pequenos (4 a 5 anos); textos sem "família". Detalhes em `docs/especificacao.md`. Conferido num emulador Android 16 com os 3 botões (`Android16_botoes`).
- [x] Código ofuscado nos pacotes (`tool/pacote.sh`), 18/11/2026. Conferido: os nomes somem do código compilado e o app funciona igual.
- [x] Conta da Play Console verificada (18/11/2026). Material da loja em `docs/loja/`: textos, ícone 512, gráfico de recursos e o roteiro passo a passo (`docs/loja/roteiro-play-console.md`).
- [x] 18/11/2026: app criado na Play Console, todas as declarações preenchidas (respostas em `docs/play-console-privacidade.md`), página da loja completa e **versão 1 (1.0.0) do teste fechado "Alpha" enviada para análise** (país: Brasil; lista de e-mails "Testadores"). Classificação IARC: Livre/3 anos fora do Brasil e **14 anos no Brasil** (por causa da compra). Inscrito no programa "Aprovado por professores".
- [x] Código de revisor do Google (7 toques na versão, tela Sobre) e porta dos pais antes da compra. O código fica só em `app/codigo-revisor.txt` (fora do Git) e na Play Console.
- [x] Teste fechado aprovado; link de participação enviado aos testadores. Em 23/11/2026: 19 convidados e 12 participando continuamente (contagem dos 14 dias começou ~20/11; previsão ~4/12/2026).
- [x] 23/11/2026: perfil de comerciante (pessoa física, "Vilela Digit", taxa de 15%) criado pela sessão do outro app. **Produto `premium` criado e ativo** (Produtos únicos → opção de compra `premium`, "Comprar", compatível com versões anteriores, conteúdo digital, R$ 9,90 no Brasil e preços convertidos em 174 países). Teste de licença: a lista "Testadores" está marcada (vale para a conta toda), então a compra deles é de teste e o Premium fica para sempre; desmarcar depois do lançamento.
- [ ] Testar a compra no celular com o app instalado pela Play Store (deve aparecer "Pedido de teste"). Confirmar o micro-depósito da conta bancária (Perfil para pagamentos → Formas de pagamento). Guardar `app/simbolos/1.0.0+1-loja/` e `1.0.1+2-loja/` no Drive.
- [x] Capturas de tela da loja: 6 imagens em `docs/loja/telas/` (prints do emulador em `originais/`, montagem por `tool/telas_loja.py`).
- [ ] Ligar a **Proteção automática** do Google Play (Play Console > Integridade do app), quando a conta estiver liberada.
- [ ] Verificar as compras num servidor (Supabase), para barrar Premium pirata. Fica para depois do lançamento.
- [ ] Conferir no celular de verdade: som no modo Som, só a vibração de toque do celular no Vibrar/Silencioso, nada no Não perturbe.

- [ ] **Testar tudo no aparelho de verdade.** No Linux, o emulador ficou travando para o Fernando. Do lado do Android o app respondia normalmente (comandos `adb` funcionavam e as telas abriam em menos de 0,5 s). A suspeita é a janela do emulador naquele computador.
- [ ] Revisão humana do conteúdo: ver `docs/revisao-conteudo.md`.
- [ ] **Voltar o tema "família" junto com a competição entre famílias (Grupos).** Em 18/11/2026 o 1.0 passou a falar de jogo individual: saíram "para toda a família" da primeira tela, "comparar com a família" do Desafio do dia, a página "Jogar em família" do Como jogar (virou "Jogadores") e as menções na política e nos termos. Continua sendo possível ter mais de um jogador no celular. Quando Grupos chegar, rever esses textos e o Placar da família (`mostrarPlacarFamilia`).
- [ ] Os pontos feitos antes da mudança de pontuação (por exemplo, os 225 do Theo no emulador do Linux) continuam na escala antiga. Na máquina nova o banco começa vazio.

**Fase 4**

- [x] Política de privacidade escrita (`app/assets/textos/politica-de-privacidade.md`), com página web gerada em `docs/privacidade/index.html` (`python3 tool/gerar_politica_html.py`). Tela **Sobre e privacidade** no app (toque no rodapé "Vilela Digit" da primeira tela).
- [x] E-mail de contato na política: fernando.vilela@vileladigit.com.br, site https://vileladigit.com.br (trocados em 23/11/2026; antes vileladigit@gmail.com).
- [x] Política publicada em https://fjackvil.github.io/palavras-cruzadas-privacidade/ (repositório público fjackvil/palavras-cruzadas-privacidade, GitHub Pages). Esse é o link para a Play Console.
- [x] Premium: **compra única de R$ 9,90** ("Premium", produto `premium`), pelo plugin `in_app_purchase`. Tela "Seja Premium" com comparação grátis × Premium, comprar e restaurar compra. Cópia local do Premium no banco (funciona offline).
- [x] Plano grátis: Leve e Médio, 1 tema por categoria (12 temas), 3 desafios e 3 dicas por dia, 2 jogadores e até 3 pendentes, **contados por celular** (somando os jogadores, e apagar ou criar jogador não zera; o desafio do dia não conta) (o desafio do dia não conta; dá para apagar um pendente). Tudo o que é pago aparece com 🔒 e leva à tela do Premium. Limites em `app/lib/dominio/plano.dart`.
- [ ] Criar o produto `premium` na Play Console e testar a compra numa faixa de teste (ver `docs/play-console-privacidade.md`). No emulador e em APK instalado fora da loja, o botão Comprar só avisa que a compra não está disponível.
- Em versão de teste (`flutter run` sem `--release`), a tela do Premium tem um botão "Simular Premium" para conferir os bloqueios.
- [ ] Chave de assinatura do app, conta de desenvolvedor no Google Play e teste fechado.
- Ordem combinada: teste fechado (14 dias) → lançamento 1.0 sem Grupos → Grupos e Supabase depois, como atualização.
- [x] Termos de uso escritos (`app/assets/textos/termos-de-uso.md`), mostrados no app (Sobre e privacidade) e publicados em https://fjackvil.github.io/palavras-cruzadas-privacidade/termos/
- [x] Conta de desenvolvedor pessoal criada no Google Play (nome "Vilela Digit"). Status de comerciante: **comerciante**; publicar só no Brasil.
- [ ] Concluir as verificações da conta (identidade, celular Android, telefone).
- [x] Chave de upload criada (`~/.chaves/palavras-cruzadas-upload.jks`, certificado "CN=Vilela Digit") e primeiro pacote `.aab` gerado (versão 1.0.0+1). Como gerar de novo: seção "Pacote para a Play Store" abaixo.
- Respostas para a Play Console (Conteúdo do app, Segurança dos dados, Famílias, classificação): `docs/play-console-privacidade.md`.

### Decisões tomadas nesta etapa

Todas registradas também em `docs/especificacao.md`.

- Nome: "Palavras Cruzadas", no lugar de "Cruza Letra".
- O ícone do app é um desenho de cruzadas. O logo da Vilela Digit fica dentro do app.
- Caça-palavras com todas as direções em todos os níveis.
- Pontuação 10 vezes menor do que a proposta original.
- Cronômetro começa na primeira jogada.
- Foto do jogador pelo plugin `image_picker`. A foto fica só no celular.

### Para o Claude Code na outra máquina

Abra a pasta do repositório e peça, por exemplo:

> Leia o CLAUDE.md e o docs/continuar-aqui.md e continue a fase 3 pelo placar da família.

---

## 2. Passo a passo no Windows 11

### Links para baixar

Todos são sites oficiais. Dá para instalar pelo link ou pelo comando `winget` de cada passo; os dois dão no mesmo.

| Programa | Para que serve | Link |
| --- | --- | --- |
| Git para Windows | Baixar e enviar o projeto do GitHub | <https://git-scm.com/download/win> |
| Android Studio | Android SDK e emulador | <https://developer.android.com/studio> |
| Flutter (stable) | Compilar e rodar o app | <https://docs.flutter.dev/get-started/install/windows/mobile> |
| Flutter, todas as versões (arquivo .zip) | Se quiser escolher a versão (use 3.50 ou mais nova) | <https://docs.flutter.dev/release/archive> |
| VS Code (opcional) | Editor de código | <https://code.visualstudio.com/download> |
| Extensão Flutter do VS Code (opcional) | Rodar e depurar pelo editor | <https://marketplace.visualstudio.com/items?itemName=Dart-Code.flutter> |
| Claude Code (opcional) | Continuar o desenvolvimento com o Claude | <https://claude.com/claude-code> |
| Chaves SSH do GitHub | Página para cadastrar a chave da conta fjackvil (entre com ela antes) | <https://github.com/settings/keys> |
| Repositório do projeto | Ver o código e os commits no navegador | <https://github.com/fjackvil/app_palavras_cruzadas> |

Os comandos abaixo são para o **PowerShell**: menu Iniciar, digite "PowerShell" e abra. Onde aparece "reinicie o PowerShell", feche a janela e abra outra, para ele enxergar os programas novos.

### Passo 1: Git

Download: <https://git-scm.com/download/win> (pode aceitar todas as opções padrão do instalador), ou pelo PowerShell:

```powershell
winget install --id Git.Git -e
```

Reinicie o PowerShell e confira com `git --version`.

### Passo 2: chave SSH da conta pessoal do GitHub (fjackvil)

O repositório é da conta pessoal. Se essa máquina também tiver a conta de trabalho, **não mexa na configuração global do git**. Use a chave e o apelido abaixo, como no Linux.

1. Crie a chave:

   ```powershell
   ssh-keygen -t ed25519 -C "pc-windows-pessoal" -f $HOME\.ssh\github_fjackvil
   ```

   Pode deixar a senha vazia ou criar uma.

2. Crie o arquivo `C:\Users\<seu usuário>\.ssh\config`, sem extensão, com este conteúdo:

   ```
   Host github-pessoal
       HostName github.com
       User git
       IdentityFile ~/.ssh/github_fjackvil
       IdentitiesOnly yes
   ```

3. Copie a chave pública:

   ```powershell
   Get-Content $HOME\.ssh\github_fjackvil.pub | Set-Clipboard
   ```

4. No GitHub, **entrando com a conta fjackvil**, abra <https://github.com/settings/keys> (Settings → SSH and GPG keys) → New SSH key, cole a chave e salve.

5. Teste a conexão. A resposta deve ser "Hi fjackvil!":

   ```powershell
   ssh -T git@github-pessoal
   ```

### Passo 3: baixar o projeto

```powershell
mkdir C:\dev
cd C:\dev
git clone git@github-pessoal:fjackvil/app_palavras_cruzadas.git
cd app_palavras_cruzadas
git config user.name "Fernando Jackson Vilela"
git config user.email "<seu e-mail pessoal>"
```

O `git config` sem `--global` vale só para este projeto.

### Passo 4: Android Studio, SDK e emulador

1. Instale o Android Studio. Download: <https://developer.android.com/studio>, ou pelo PowerShell:

   ```powershell
   winget install --id Google.AndroidStudio -e
   ```

2. Abra o Android Studio e siga o assistente com a opção **Standard**. Ele baixa o Android SDK em `C:\Users\<você>\AppData\Local\Android\Sdk`.

3. Ainda no Android Studio, abra **More Actions → SDK Manager → SDK Tools** e marque:
   - Android SDK Command-line Tools (latest)
   - Android SDK Platform-Tools
   - Android Emulator

   Depois clique em Apply.

4. Ligue a aceleração do emulador. Ela evita a lentidão que tivemos no Linux.
   1. Menu Iniciar → "Ativar ou desativar recursos do Windows".
   2. Marque **Plataforma do Hipervisor do Windows** e dê OK.
   3. Reinicie o computador.
   4. Se o emulador reclamar de virtualização, ative "Intel VT-x" ou "AMD-V/SVM" na BIOS.

5. Crie o celular virtual:
   1. Abra **More Actions → Virtual Device Manager → Create device**.
   2. Escolha **Pixel 7** e o sistema **API 34** (a versão com Google Play, x86_64).
   3. Em "Show Advanced Settings", coloque **RAM 4096 MB** e **Graphics: Hardware**.

### Passo 5: Flutter

1. Baixe o Flutter **stable** (versão 3.50 ou mais nova), no arquivo `.zip`. Extraia para `C:\dev\flutter`.
   - Página de instalação: <https://docs.flutter.dev/get-started/install/windows/mobile>
   - Lista de todas as versões, se precisar de uma específica: <https://docs.flutter.dev/release/archive> (aba Windows, canal Stable)
   - Não use `C:\Program Files`: o Flutter precisa escrever na pasta.
   - Também dá para baixar com o git: `git clone -b stable https://github.com/flutter/flutter.git C:\dev\flutter`.

2. Coloque o Flutter no PATH:

   ```powershell
   [Environment]::SetEnvironmentVariable("Path", [Environment]::GetEnvironmentVariable("Path","User") + ";C:\dev\flutter\bin", "User")
   ```

   Reinicie o PowerShell.

3. Configure e confira:

   ```powershell
   flutter config --no-analytics
   flutter doctor --android-licenses
   flutter doctor
   ```

   - No `--android-licenses`, responda `y` a todas.
   - O `flutter doctor` precisa mostrar ✓ em "Flutter" e em "Android toolchain". Avisos sobre Chrome, Visual Studio ou web podem ser ignorados: o app é só Android.

### Passo 6: rodar os testes e o app

```powershell
cd C:\dev\app_palavras_cruzadas\app
flutter pub get
flutter analyze
flutter test
```

O resultado esperado é "No issues found!" e "All tests passed!".

Para abrir no emulador:

1. No Android Studio, abra o Device Manager e toque em ▶ no Pixel 7. Espere o Android ligar.
2. Rode, no PowerShell:

   ```powershell
   flutter devices
   flutter run --release
   ```

   O `flutter devices` precisa listar o emulador.

Use **`--release`**. Sem ele, o app roda em modo de depuração, que no emulador fica muito lento e parece travado.

Teclas no PowerShell enquanto o app roda:
- `q` fecha o app.
- Para ver uma alteração no código com `--release`, feche com `q` e rode `flutter run --release` de novo.

### Passo 7 (opcional): instalar no celular sem modo desenvolvedor

Não precisa ligar o modo desenvolvedor, então os apps de banco continuam funcionando.

1. Gere o arquivo do app:

   ```powershell
   cd C:\dev\app_palavras_cruzadas\app
   flutter build apk --release
   ```

   O arquivo fica em `app\build\app\outputs\flutter-apk\app-release.apk` e tem cerca de 23 MB.

2. Mande para o celular por WhatsApp (para você mesmo), Google Drive ou cabo USB, como arquivo.
3. No celular, toque no arquivo. O Android pede para permitir instalar apps "desta fonte" (do WhatsApp, do Drive etc.). Permita só para ela e instale.
4. Por enquanto o app vem assinado com a chave de teste do Flutter. Isso serve para testar, mas não para a Play Store: a chave definitiva é da fase 4 e **nunca vai para o git**.

### Passo 8 (opcional): Claude Code e editor

- **VS Code:** download em <https://code.visualstudio.com/download>, ou `winget install --id Microsoft.VisualStudioCode -e`. Depois instale a extensão Flutter (ela instala a de Dart junto): <https://marketplace.visualstudio.com/items?itemName=Dart-Code.flutter>.
- **Claude Code:** download e instruções em <https://claude.com/claude-code>. Depois abra a pasta `C:\dev\app_palavras_cruzadas` e peça para continuar a partir deste arquivo.

### Problemas comuns

| Problema | O que fazer |
| --- | --- |
| `flutter` não é reconhecido | O PATH não pegou. Reinicie o PowerShell, ou confira se `C:\dev\flutter\bin` está nas variáveis de ambiente do usuário. |
| "Android license status unknown" | Rode `flutter doctor --android-licenses` e aceite tudo. |
| `cmdline-tools component is missing` | Volte ao Passo 4.3 e marque "Android SDK Command-line Tools". |
| Emulador muito lento ou travando | Confira o Passo 4.4 (hipervisor) e se o Graphics está em "Hardware". Use `flutter run --release`. |
| `Permission denied (publickey)` no git | Teste `ssh -T git@github-pessoal`. Confira se a chave foi adicionada na conta **fjackvil** e se o arquivo `config` não ficou com extensão `.txt`. |
| Primeiro `flutter run` demorado (vários minutos) | Normal: ele baixa o Gradle e as dependências do Android só na primeira vez. |

---

## 3. Pacote para a Play Store

### A chave de upload

- **Arquivo:** `~/.chaves/palavras-cruzadas-upload.jks` no computador Linux antigo (não está no `servidor-fernando`), fora do projeto, com o alias `upload`.
- **Senha:** fica em `app/android/key.properties`, que **nunca vai para o git** (está no `.gitignore`).
- **Cópia de segurança:** guarde a chave e a senha fora do computador (pendrive, gerenciador de senhas, Drive pessoal). Se a chave se perder, o Google consegue trocar a chave de upload pela "assinatura de apps do Google Play", mas leva alguns dias.
- **Em outra máquina (Windows):** copie o `.jks` para, por exemplo, `C:\Users\<você>\.chaves\` e crie `app\android\key.properties` com:

  ```
  storePassword=<senha>
  keyPassword=<senha>
  keyAlias=upload
  storeFile=C:/Users/<você>/.chaves/palavras-cruzadas-upload.jks
  ```

  Sem esse arquivo, o build continua funcionando, mas assina com a chave de teste. Esse pacote não é aceito pela loja como atualização.

### Gerar o pacote

Na pasta do projeto (no Windows, use o **Git Bash**):

```bash
tool/pacote.sh loja
```

O script gera o pacote com o **código ofuscado**: os nomes de dentro do app viram letras sem sentido, o que dificulta quem tentar estudar o app para burlar o Premium. Por baixo ele roda:

```bash
cd app
flutter build appbundle --release --obfuscate --split-debug-info=simbolos/1.0.0+1-loja
```

**Guarde os símbolos.** Eles ficam em `app/simbolos/<versão>-loja/`, não vão para o Git e são o mapa para ler relatórios de erro do código ofuscado. Copie a pasta de cada versão enviada à loja para um lugar seguro, por exemplo o Google Drive.

O pacote fica em `app/build/app/outputs/bundle/release/app-release.aab`. Ele tem cerca de 60 MB porque leva as versões para todos os tipos de celular; cada pessoa baixa só a parte do aparelho dela, uns 20 MB.

Para conferir se saiu assinado com a chave certa, rode o comando abaixo. A resposta deve mostrar `Owner: CN=Vilela Digit`:

```bash
keytool -printcert -jarfile app/build/app/outputs/bundle/release/app-release.aab
```

### A cada novo envio para a loja

Aumente o número depois do `+` em `app/pubspec.yaml`. Por exemplo, `version: 1.0.0+1` vira `1.0.1+2`. A Play Store recusa um pacote com o mesmo número (versionCode) de um já enviado.

### Emulador depois da chave

Agora o `flutter run --release` assina com a chave de upload. Se o emulador tiver uma versão instalada com a chave de teste, a instalação falha por assinatura diferente. Desinstale antes, lembrando que isso apaga os dados de teste do emulador:

```bash
~/Android/Sdk/platform-tools/adb uninstall com.vileladigit.palavrascruzadas
```

## 4. Versão de teste com o Premium liberado (só para você)

Serve para testar o app completo no seu celular sem comprar nada e sem a Play Store.

### Gerar

```bash
tool/pacote.sh teste
```

Também sai com o código ofuscado. Os símbolos ficam em `app/simbolos/<versão>-teste/` (não precisa guardar, é só para teste).

O arquivo fica em `app/build/teste/palavras-cruzadas-teste-premium.apk` (cerca de 21 MB). Ele serve para quase todo celular Android feito a partir de 2017. Para um celular muito antigo, use o `app-armeabi-v7a-release.apk` da mesma pasta.

### O que essa versão faz

- **Abre com tudo liberado:** a primeira tela mostra "⭐ Premium ativo" e a tela Sobre mostra "🧪 teste com Premium liberado".
- **Não fala com a loja e não grava compra nenhuma.**

### Instalar no celular

Não precisa de modo desenvolvedor.

1. Mande o APK para você mesmo pelo WhatsApp ou pelo Google Drive.
2. No celular, toque no arquivo.
3. O Android pede para permitir instalar "desta fonte" (WhatsApp, Drive). Permita só para ela e instale.

### Cuidados

- **Nunca envie essa versão para a Play Store.** A loja recebe só o `.aab`, gerado sem `PREMIUM_LIBERADO`, como na seção 3. Um teste automático confere que o padrão é desligado.
- **Antes de instalar pela Play Store** (teste fechado ou versão final), desinstale essa versão de teste. A Play Store assina o app com a chave do Google, e o Android não deixa trocar um app instalado por outro com assinatura diferente.

