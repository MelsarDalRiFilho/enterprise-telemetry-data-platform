#!/usr/bin/env bash
# Read-only preflight; never creates or deletes resources.
set -euo pipefail
: "${AWS_PROFILE:?Defina o perfil AWS autorizado explicitamente}"
: "${AWS_REGION:?Defina a região AWS autorizada explicitamente}"
: "${ETDP_EXPECTED_ACCOUNT:?Defina o ID da conta de laboratório autorizada}"
command -v aws >/dev/null || { echo "AWS CLI não instalado" >&2; exit 1; }
actual="$(aws --profile "$AWS_PROFILE" --region "$AWS_REGION" sts get-caller-identity --query Account --output text)"
if [[ "$actual" != "$ETDP_EXPECTED_ACCOUNT" ]]; then
    echo "Conta inesperada: operação interrompida" >&2
    exit 2
fi
echo "Identidade validada. Região informada: $AWS_REGION. Confirme SCP e disponibilidade com administrador; isso não autoriza deploy."
