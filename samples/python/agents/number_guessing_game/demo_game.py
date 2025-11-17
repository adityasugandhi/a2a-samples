#!/usr/bin/env python3
"""Simple automated demo of the number guessing game."""

import json
from utils.protocol_wrappers import send_text, send_followup
from config import AGENT_ALICE_PORT, AGENT_CAROL_PORT

def demo_game():
    """Play an automated demo game."""
    print("=" * 60)
    print("A2A Multi-Agent Number Guessing Game Demo")
    print("=" * 60)
    print("\nThree agents working together:")
    print("  - AgentAlice (port 8001): Picks secret number & evaluates guesses")
    print("  - AgentCarol (port 8003): Creates visualizations of guess history")
    print("  - AgentBob: CLI frontend (we're simulating it)")
    print("\n" + "=" * 60 + "\n")

    guesses = [50, 75, 63, 69, 66, 64, 65]
    game_history = []

    for guess in guesses:
        print(f"\n🎯 Making guess: {guess}")

        # Send guess to Alice
        alice_task = send_text(AGENT_ALICE_PORT, str(guess))

        # Get Alice's response
        if hasattr(alice_task, 'artifacts') and alice_task.artifacts:
            response_text = ""
            for part in alice_task.artifacts[0].parts:
                if hasattr(part, 'text'):
                    response_text += part.text

            print(f"   Alice says: {response_text}")

            # Track history
            game_history.append({"guess": guess, "result": response_text})

            # Check if we won
            if "correct" in response_text.lower():
                print("\n" + "=" * 60)
                print("🎉 WON! Let's get a visualization from Carol...")
                print("=" * 60)

                # Request visualization from Carol
                payload = json.dumps({'action': 'visualize', 'history': game_history})
                carol_task = send_text(AGENT_CAROL_PORT, payload)

                if hasattr(carol_task, 'artifacts') and carol_task.artifacts:
                    viz_text = ""
                    for part in carol_task.artifacts[0].parts:
                        if hasattr(part, 'text'):
                            viz_text += part.text
                    print("\n📊 Carol's visualization:")
                    print(viz_text)

                break

    print("\n" + "=" * 60)
    print("Demo complete! All agents communicated via A2A protocol.")
    print("=" * 60)

if __name__ == "__main__":
    demo_game()
