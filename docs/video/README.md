# Vídeo explicativo (4/12/2026)

Vídeo vertical (1080x1920, ~1min25) mostrando o app em uso: criar o jogador, escolher temas, jogar uma cruzada
(dica, cruzamento, revelar letra), caça-palavras, desafio do dia com a sequência 🔥, recordes e conquistas,
compartilhar o resultado, o nível Pequenos e o encerramento "Baixe na Play Store". Mesmo processo e estilo do vídeo
do Consumo em Cruzeiros: narração só com a voz do Fernando (repo `voz`; a pedido dele, sem a Alice), legendas pelo Whisper e montagem
com ffmpeg no servidor-fernando (`~/video-palavras`).

Link para postar junto: https://play.google.com/store/apps/details?id=com.vileladigit.palavrascruzadas

- `roteiro.json`: título e fala de cada cena (`voz_texto` = grafia só para a voz, como "Vilela Díjit").
- `scripts/a.sh`, `scripts/rec.sh` e `scripts/k.sh`: toques no emulador (`adb input`), gravação de cada cena
  (`screenrecord`) e digitação no teclado do app. `scripts/ver.sh NOME` manda a cena para o servidor e traz uma
  folha de quadros para conferir.
- No servidor: `takes.py` (3 tomadas de cada fala) → `escolher_take.py` (Whisper; fica com a mais fiel e, no empate,
  a mais curta; descarta tomada com o timbre escorregado para outra voz) → `legendas.py` → `montar.py`. `gerar_voz.py` e `ouvir.py` servem para refazer ou conferir uma fala.
  Whisper com `~/git/voz/venv-voz/bin/python`; `montar.py` com `~/git/cineflashhq/venv/bin/python` (Pillow).
- `montar.py` encurta as pausas da gravação (tempo em que a tela não muda, ignorando o cronômetro) para no máximo
  0,7 s, acelera até 1,8x quando a gravação é mais longa que a fala e junta cenas gravadas em partes (`TRECHOS`).
- O `.mp4` e as gravações (`scripts/cenas/`) não vão para o Git.

## Como foi gravado

- Emulador `Android16_botoes` (1080x2400) no notebook, sem janela (`emulator -avd Android16_botoes -no-window`),
  relógio fixo em 9:30 pelo modo demonstração da barra do Android.
- App em release com o Premium liberado: `flutter build apk --release --dart-define=PREMIUM_LIBERADO=true`,
  compilado numa cópia do `app/` fora do repositório, para não mexer no `app/build`. Nessa cópia foi preciso
  desligar o `lintVital*` do Gradle (falha interna do lint no `in_app_purchase`); o código do app não mudou.
- Jogadora "Ana", 12 anos (Médio). Sem WhatsApp no emulador, o botão abre o Chrome: a cena corta antes disso e
  mostra o texto pronto pelo "Outros apps".
- O desafio do dia gravado é o de 4/12/2026.

## Pronúncia e timbre (4/12/2026)

- O Fernando validou de ouvido e entraram no dicionário comum (`~/git/voz/pronuncia.json`, só para a Qwen): app →
  épi, escolha → iscôlha, toque → tóqui, recordes → recórdis, WhatsApp → uátizápi, letra → lêtra.
- "Este app" embolava: na abertura a voz diz "Esse app" (`voz_texto`); a legenda continua "Este app".
- Uma tomada da fala do WhatsApp saiu com outro timbre (mais parecida com a voz Alex). Desde então o `voz_qwen.py`
  do repo `voz` confere o timbre de cada fala e refaz a que escorregar, para todos os projetos.
