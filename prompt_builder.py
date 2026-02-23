def build_messages(system_prompt, memory, user_input):
    messages = [{"role": "system", "content": system_prompt}]
    messages.extend(memory.get_context_window())
    return messages