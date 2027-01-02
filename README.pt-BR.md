# Idea to Game

[English](README.md)

Uma skill de IA que leva você de uma ideia solta a um protótipo jogável e gostoso de jogar. Ela faz uma pergunta por vez, sempre com sugestão, então você não precisa entender de criação de jogos para começar.

A skill está escrita em inglês, mas conversa com você em português.

## Instalação

**Claude Code e outros agentes com suporte a skills**

```
npx skills@latest add richenberg/idea-to-game
```

Depois digite `/idea-to-game` ou diga "quero criar um jogo".

**Manual, no Claude Code:** copie a pasta `skills/idea-to-game` para `~/.claude/skills/`.

**Qualquer outro chat de IA:** baixe [`idea-to-game.md`](idea-to-game.md), anexe a uma conversa e escreva: "Siga este guia e me ajude a criar meu jogo."

## O que acontece

1. **Design:** frase, gênero, sensação, câmera, loop, risco e diferencial
2. **Escopo e técnica:** estilo visual, MVP, engine, ferramentas, backup e preparo do computador
3. **Documentação:** GDD curto, sessão de grill para achar furos e registro de decisões
4. **Visual Library e som:** paleta, âncoras de estilo, HUD, logo, direção de som e uma página de prompts de imagem prontos para copiar
5. **Protótipo:** feio de propósito, para descobrir se diverte
6. **Juice e produção:** impacto, som e movimento, depois tarefas pequenas, com uma sessão de beleza opcional para jogos 3D

Há um modo completo, um rápido para jams e um de resgate para jogos já começados.

## Bom saber

- Recomenda Three.js por padrão, explica o motivo e indica outra engine quando ela serve melhor.
- Discorda de você quando o escopo não cabe no seu tempo. A decisão final é sua.
- Blender, Tripo AI, ElevenLabs e a skill de grill são opcionais.

## Créditos

A sessão de grill opcional usa as [skills de Matt Pocock](https://github.com/mattpocock/skills). As lentes de design são inspiradas no [Deck of Lenses de Jesse Schell](https://deck.artofgamedesign.com). Este projeto não tem vínculo com nenhum dos dois.

[Licença MIT](LICENSE)
