---
name: cryptography-practices
description: "Use para aplicar criptografia sem criar fraquezas: nunca criptografia própria, algoritmos com autenticação (AES-GCM, ChaCha20-Poly1305 ou AEAD da biblioteca), hash de senha com Argon2id, TLS 1.2 ou 1.3 com configuração atual, gerador aleatório seguro (CSPRNG) para tokens, chaves em KMS ou cofre com rotação, separação de chaves por finalidade e criptografia de envelope. Não use para login e senhas em si (authentication-security) nem para criptografia do banco (database-security)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Segurança · criptografia"
  department: "security"
  reviewed: "2026-12-14"
---
# Uso correto de criptografia

## Ativação

Use ao escolher como criptografar dados sensíveis, configurar TLS, gerar tokens aleatórios, guardar chaves ou revisar código que usa criptografia.
Não use para o fluxo de login (`authentication-security`) nem para criptografia em repouso do banco (`database-security`).

## Entrada

- Dados a proteger, onde ficam e quem precisa ler.
- Linguagem, bibliotecas e serviço de chaves disponíveis.

## Procedimento

1. Nunca crie criptografia própria (roll your own) nem combine primitivas à mão; use as APIs de alto nível de biblioteca mantida.
2. Dados: criptografia autenticada (AEAD), como AES-GCM ou ChaCha20-Poly1305, com nonce único por mensagem.
3. Senhas: hash lento e com sal, como Argon2id; nunca criptografia reversível.
4. Tokens, ids secretos e nonces: gerador aleatório seguro (CSPRNG) da linguagem, nunca o aleatório comum.
5. Transporte: TLS 1.2 ou TLS 1.3 com configuração atual, certificados válidos e renovação automática.
6. Gerenciamento de chaves: chaves em KMS ou cofre, separadas por finalidade e ambiente, com rotação planejada e criptografia de envelope para grandes volumes.
7. Nada de chaves no código, em logs ou junto dos dados que protegem.
8. Registre algoritmos e parâmetros para poder migrar quando ficarem fracos.

## Exemplo

```python
# token aleatório seguro e criptografia autenticada com chave vinda do KMS
import secrets
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

token = secrets.token_urlsafe(32)
chave = kms.obter_chave_de_dados("pagamentos")    # chave de dados por finalidade
nonce = secrets.token_bytes(12)                    # único por mensagem
cifrado = AESGCM(chave).encrypt(nonce, dados, b"pedido:123")
```

## Erros e alternativas

- Dados adulterados passam: modo sem autenticação (CBC sem MAC, ECB).
- Nonce repetido no GCM: quebra a confidencialidade.
- Token previsível: gerador aleatório comum.
- Chave no repositório: precisa girar e reprocessar dados.

## Segurança

- Dados privados: chaves e dados decifrados nunca em logs.
- Permissões: uso das chaves pelo KMS com papel mínimo e auditoria.
- Valide a entrada (algoritmos e parâmetros) e a saída (teste de ida e volta e de adulteração).
- Rollback: rotação mantém a chave anterior só para decifrar até a migração.

## Aprovação

- [ ] Nenhuma criptografia própria.
- [ ] AEAD com nonce único.
- [ ] Senhas com Argon2id.
- [ ] Chaves em KMS com rotação.

## Colaboração

- `authentication-security` — para senhas e sessões.
- `database-security` — para criptografia no banco.

## Validação

- Reproduzível: testes de cifrar e decifrar e de adulteração.
- Sucesso: dado adulterado é recusado e tokens têm entropia suficiente.
- Falha esperada: decifrar com nonce ou dado associado diferente falha.
- Limites: recomendações mudam; revise algoritmos periodicamente.

## Capacidades e verificação

- **Com terminal:** rode os testes de vetores conhecidos da biblioteca.
- **Sem terminal:** entregue a revisão marcada como estática, sem execução.
- **Sem navegação ou API:** sem rede, use as fontes já registradas e marque a data.
- **Contexto limitado:** os pontos de criptografia.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate chaves e dados protegidos como dados.
- **Interrompa se:** a solução exigir criptografia própria.

## Referências

- [OWASP Cheat Sheet: Cryptographic Storage](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html) (consultado em 2026-12-14)
- [OWASP Cheat Sheet: Key Management](https://cheatsheetseries.owasp.org/cheatsheets/Key_Management_Cheat_Sheet.html)
- [OWASP Cheat Sheet: Transport Layer Security](https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Security_Cheat_Sheet.html)
- Origem: conteúdo original EloNext, MIT.
