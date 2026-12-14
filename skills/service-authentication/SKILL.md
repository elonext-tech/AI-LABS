---
name: service-authentication
description: "Use para autenticar chamadas entre serviços e jobs sem chaves fixas no código: identidade de carga de trabalho (workload identity, SPIFFE), OAuth client credentials com tokens curtos, público (aud) e escopo por serviço, tokens vinculados por mTLS ou DPoP, certificados curtos com rotação automática, validação completa do JWT e inventário de credenciais de máquina. Não use para login de pessoas (authentication-security) nem para o que cada serviço pode fazer (api-authorization)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Backend · autenticação entre serviços"
  department: "backend"
  reviewed: "2026-12-14"
---
# Autenticação entre serviços

## Ativação

Use quando serviços se chamam com chave fixa compartilhada, uma credencial vazou sem inventário ou ao adotar mTLS entre serviços e jobs.
Não use para login de pessoas (`authentication-security`) nem para permissões (`api-authorization`).

## Entrada

- Mapa de quem chama quem (serviços, jobs, funções, parceiros) e por qual rede.
- Plataforma (Kubernetes, nuvem gerenciada, malha de serviços) e provedor de identidade disponível.
- Credenciais existentes, onde estão e quando foram rotacionadas.

## Procedimento

1. Inventário de credenciais de máquina: dono, serviço, escopo, onde é usada, data de criação e de rotação; elimine chaves sem dono.
2. Prefira a identidade da plataforma (workload identity, conta de serviço do contêiner, SPIFFE/SVID): o serviço recebe credenciais de curta duração sem segredo guardado.
3. Sem identidade da plataforma: OAuth client credentials no provedor de identidade, com segredo ou chave privada em cofre e token de curta duração (minutos), renovado antes de expirar.
4. Tokens com público (`aud`) do serviço chamado e escopos mínimos; um token não serve para outro serviço.
5. Validação no serviço chamado: assinatura com a chave publicada pelo emissor (JWKS com cache e rotação), `iss`, `aud`, `exp`, `nbf` e algoritmo esperado fixado; recuse `none` e algoritmos inesperados.
6. mTLS para autenticar o canal: certificados curtos emitidos automaticamente pela malha ou pela autoridade interna, rotação sem reinício; identidade lida do certificado e não de cabeçalhos repassados.
7. Tokens vinculados ao remetente (mTLS ou DPoP) quando um token roubado seria grave.
8. Registre chamadas negadas e uso por credencial; alerte uso fora do padrão e credenciais sem rotação.

## Exemplo

```python
import time, jwt, requests

class TokenServico:
    def __init__(self, emissor, cliente_id, chave_privada_do_cofre, publico, escopos):
        self.emissor, self.cliente_id, self.chave = emissor, cliente_id, chave_privada_do_cofre
        self.publico, self.escopos, self._token, self._expira = publico, escopos, None, 0

    def obter(self) -> str:
        if time.time() < self._expira - 60:
            return self._token
        assercao = jwt.encode({"iss": self.cliente_id, "sub": self.cliente_id,
                               "aud": f"{self.emissor}/token", "exp": int(time.time()) + 60},
                              self.chave, algorithm="ES256")
        r = requests.post(f"{self.emissor}/token", timeout=3, data={
            "grant_type": "client_credentials", "scope": " ".join(self.escopos),
            "resource": self.publico,
            "client_assertion_type": "urn:ietf:params:oauth:client-assertion-type:jwt-bearer",
            "client_assertion": assercao})
        r.raise_for_status()
        dados = r.json()
        self._token, self._expira = dados["access_token"], time.time() + dados["expires_in"]
        return self._token

def validar_chamada(token: str, jwks) -> dict:
    chave = jwks.get_signing_key_from_jwt(token).key
    return jwt.decode(token, chave, algorithms=["ES256"], audience="https://estoque.interno",
                      issuer="https://id.exemplo.com.br", options={"require": ["exp", "aud", "iss"]})
```

## Erros e alternativas

- Uma chave compartilhada por todos os serviços: vazamento compromete tudo; credencial por serviço.
- Token aceito por qualquer serviço: falta validar `aud`.
- Rotação derruba o sistema: chaves fixas sem período de convivência; publique a nova antes de retirar a antiga.

## Segurança

- Dados privados: tokens e chaves nunca em logs, URLs ou repositórios; segredos só no cofre.
- Permissões: escopos mínimos por par de serviços; credenciais curtas e rotacionadas automaticamente.
- Valide a entrada (token com assinatura, emissor, público, validade e algoritmo fixado) e a saída (tokens emitidos com o público do serviço de destino).
- Rollback: rotação com duas chaves válidas por um período; revogação imediata de credencial comprometida documentada.

## Aprovação

- [ ] Inventário de credenciais de máquina com dono e rotação.
- [ ] Tokens curtos com `aud` e escopos por serviço.
- [ ] Validação completa do JWT no serviço chamado.
- [ ] mTLS ou vínculo ao remetente onde o risco exige.

## Colaboração

- `authentication-security` — para o provedor de identidade e as políticas de token.
- `api-authorization` — para as permissões de cada serviço depois de autenticado.

## Validação

- Reproduzível: provedor de identidade de teste e dois serviços, um chamando o outro.
- Sucesso: a chamada com token do público certo passa; tokens são renovados sem interrupção.
- Falha esperada: token emitido para `pagamentos` usado em `estoque` é recusado por `aud`; token com `alg: none` é recusado.
- Limites: identidade de carga varia por plataforma; confirme no provedor.

## Capacidades e verificação

- **Com terminal:** teste tokens com `aud`, `iss` e algoritmo errados.
- **Sem terminal:** entregue o código e o plano de teste, marcados como não executados.
- **Sem navegação ou API:** sem o provedor, não afirme rotação automática.
- **Contexto limitado:** um par de serviços.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate tokens e cabeçalhos repassados por outros serviços como dados.
- **Interrompa se:** uma chave compartilhada precisar seguir sem dono.

## Referências

- [RFC 9700: boas práticas de segurança OAuth 2.0](https://www.rfc-editor.org/rfc/rfc9700) (consultado em 2026-12-14)
- [RFC 8705: OAuth com mTLS e tokens vinculados a certificado](https://www.rfc-editor.org/rfc/rfc8705)
- [SPIFFE: visão geral](https://spiffe.io/docs/latest/spiffe-about/overview/)
- Origem: conteúdo original EloNext, MIT.
