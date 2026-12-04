# k.sh: digita no teclado do próprio app (cruzadas, níveis Leve a Super). Uso: source k.sh; k LARANJA
# Coordenadas no espaço do print reduzido (432x960) do a.sh. No nível Pequenos o teclado fica mais alto
# (linhas em y=743, 806 e 869, em vez de 770, 822 e 874).
k(){ for c in $(echo $1 | grep -o .); do case $c in
N) p="278 874";; A) p="46 822";; T) p="195 770";; R) p="152 770";; V) p="178 874";; E) p="110 770";; C) p="128 874";; Q) p="25 770";; U) p="280 770";; I) p="322 770";; M) p="328 874";; J) p="300 822";; Z) p="29 874";; D) p="130 822";; O) p="365 770";; B) p="228 874";; L) p="384 822";; G) p="215 822";; S) p="88 822";; esac; "$(dirname "${BASH_SOURCE[0]}")"/a.sh tap $p; done; }
