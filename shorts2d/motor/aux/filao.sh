# filao.sh LISTA: processa sem parar as linhas "NOME N TITULO [CAPA]" de LISTA (pode acrescentar linhas enquanto roda); termina na linha FIM
i=1; while :; do l=$(sed -n "${i}p" "$1"); [ -z "$l" ] && { sleep 10; continue; }; [ "$l" = FIM ] && break; bash "$(dirname "$0")/fila.sh" $l > "$1.$i.log" 2>&1; i=$((i+1)); done
