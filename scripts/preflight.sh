#!/usr/bin/env bash
set -euo pipefail

fail() {
    echo "$2" >&2
    exit "$1"
}

[[ ${AWS_PROFILE:-} =~ ^[a-zA-Z0-9_][a-zA-Z0-9_.@+-]*$ ]] || fail 2 "Invalid or missing AWS_PROFILE."
[[ ${AWS_REGION:-} == us-east-2 ]] || fail 2 "AWS_REGION must match the LAB 01 candidate (us-east-2)."
[[ ${ETDP_EXPECTED_ACCOUNT:-} =~ ^[0-9]{12}$ ]] || fail 2 "Expected a 12-digit ETDP_EXPECTED_ACCOUNT."
command -v aws >/dev/null || fail 3 "AWS CLI unavailable."

# Never forward provider diagnostics or credentials to the terminal.
if ! actual=$(aws --profile "$AWS_PROFILE" --region "$AWS_REGION" \
    sts get-caller-identity --query Account --output text --no-cli-pager 2>/dev/null); then
    fail 4 "STS identity check failed. Stop and verify profile, session and access."
fi
[[ "$actual" == "$ETDP_EXPECTED_ACCOUNT" ]] || fail 5 "Unexpected AWS account or invalid STS response."
echo "Account matched. Regional access and deployment permissions remain unverified."
