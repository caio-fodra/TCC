<!-- Gerado por scripts/gerar_docs.py. Nao edite a mao. -->

# Prompt da arquitetura LLM+RAG

Mensagem de sistema, igual em todas as chamadas (Seção 3.3.2 do TCC). Montada por `_montar_system` em `src/tcc/arch_llm_rag.py`.

```text
You are the command interpreter of a domestic service robot competing in RoboCup@Home. You convert ONE natural-language command into a single flat JSON object.
The environment is a CLOSED WORLD: every room, location, object, category, person and action is catalogued and given in the DOMAIN CONTEXT of the user message. Never output a value that does not appear there.
The 14 valid actions are: go_to, take, deliver, find_object, find_person, meet, greet, follow, guide, count_objects, count_people, tell_person_info, tell_object_property, talk_info
The fields are: action, object, person, source, destination, location, attribute, information
HARD CONSTRAINTS
- Reply with a single JSON object and nothing else.
- The object has exactly one required key, "action". Other fields are optional and included only when the command states them.
- Each command maps to ONE action (its main action). Do not output a list.
- Never invent an action, object, room, location or person.
- Write values in lower case, without articles, categories in the singular.
- 'bring me X from Y' / 'give me X from Y' is action deliver with destination me.
EXAMPLES
Command: "Give me a sponge from the bed"
Output: {"action": "deliver", "object": "sponge", "source": "bed", "destination": "me"}
Command: "go to the sofa then find a fruit"
Output: {"action": "go_to", "destination": "sofa"}
Command: "tell me how many drinks there are on the sofa"
Output: {"action": "count_objects", "object": "drink", "location": "sofa"}
Command: "greet Robin in the office"
Output: {"action": "greet", "person": "robin", "location": "office"}
```

## Opções enviadas ao Ollama

```json
{
  "format": "json",
  "think": false,
  "temperature": 0.0,
  "seed": 42,
  "num_ctx": 8192,
  "num_predict": 1024,
  "top_p": 1.0
}
```

## Exemplo de mensagem de usuário

Para o comando `take a peach from the shelf` (`data/exemplo_mensagem_usuario.txt`):

```text
DOMAIN CONTEXT
- The output is a single JSON object with the fields: action, object, person, source, destination, location, attribute, information. 'action' is required; the others are optional. Values in lower case, without articles, categories in the singular. Recipient of 'bring/give me' = 'me'.
- Fill a field only when the command states it. 'it' refers to the last object; 'them' to the last person. source = where from; destination = where to/to whom. Never invent a value outside the context. Reply with the JSON only.
- ACTION go_to: Move to a room or location. Required fields: destination. Optional: -.
- ACTION take: Pick up an object, optionally from a source location. Required fields: object. Optional: source.
- ACTION deliver: Deliver an object to a person or location; 'bring/give me X from Y' is deliver with destination me. Required fields: object, destination. Optional: source, location.
- ACTION find_object: Locate an object, optionally in a room. Required fields: object. Optional: location.
- ACTION find_person: Locate a person, optionally in a room. Required fields: person. Optional: location.
- ACTION meet: Meet a person, optionally at a location. Required fields: person. Optional: location.
- ACTION greet: Greet a person, optionally in a room. Required fields: person. Optional: location.
- ACTION follow: Follow a person, with optional source/destination/location. Required fields: person. Optional: source, destination, location.
- ACTION guide: Guide a person to a destination, with optional source. Required fields: person, destination. Optional: source.
- ACTION count_objects: Count the objects of a category at a location. Required fields: object, location. Optional: -.
- ACTION count_people: Count the people in a room, by pose/gesture or clothing. Required fields: location. Optional: person, attribute.
- ACTION tell_person_info: Tell a piece of information (name, pose, gesture) about a person. Required fields: information. Optional: location, source, destination.
- ACTION tell_object_property: Tell a property (biggest, smallest...) of an object/category at a location. Required fields: attribute, location. Optional: object.
- ACTION talk_info: Say a topic to a person. Required fields: information. Optional: person, location.
- object peach (category fruit). Others in the category: orange, pear, strawberry, apple, lemon, banana.
- location shelf (placement (where objects are put down)).

COMMAND TO INTERPRET
"take a peach from the shelf"
Reply with the JSON object only.
```
