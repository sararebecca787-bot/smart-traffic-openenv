def evaluate(env, agent, task_fn, episodes=5):
    total = 0.0

    for _ in range(episodes):
        state = env.reset()
        task_fn(env)

        done = False
        score = 0.0

        while not done:
            action = agent.act(state)
            result = env.step(action)

            score += result.reward
            state = result.state
            done = result.done

        score = max(0.0, min(1.0, score))
        total += score

    return total / episodes
