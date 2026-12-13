"""
Podcast Application - Console Interface
Creates podcast scripts based on user topics using a workflow with search and script generation agents.
"""

import asyncio
import sys
from agent_framework import AgentResponseUpdate
from workflow import workflow, ScriptApprovalRequest


# ANSI color codes
class Colors:
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    RESET = '\033[0m'
    BOLD = '\033[1m'


def show_loading(message="Processing"):
    """Show a loading indicator."""
    sys.stdout.write(f"{Colors.YELLOW}{message}... {Colors.RESET}")
    sys.stdout.flush()


def clear_loading():
    """Clear the loading indicator."""
    sys.stdout.write("\r" + " " * 80 + "\r")
    sys.stdout.flush()


async def main():
    """Run the podcast workflow application."""
    print("=" * 60)
    print("Welcome to Podcast Application")
    print("=" * 60)
    print()
    
    # Get topic from user
    topic = input("Please give topic: ").strip()
    if not topic:
        print("No topic provided. Exiting...")
        return
    
    print(f"\nStarting workflow for topic: {topic}")
    print("-" * 60)
    
    # Track current agent and pending review responses
    current_agent = None
    loading_shown = False
    stream = workflow.run(topic, stream=True)

    while True:
        pending_requests = {}
        final_output = None
        
        # Process events
        async for event in stream:
            # Agent response updates
            if event.type == "output" and isinstance(event.data, AgentResponseUpdate):
                # Get agent name from executor_id
                agent_name = event.executor_id
                
                # Print agent name header when agent changes
                if agent_name != current_agent:
                    # Clear loading indicator if shown
                    if loading_shown:
                        clear_loading()
                        loading_shown = False
                    
                    current_agent = agent_name
                    print(f"\n{Colors.BOLD}[{agent_name.upper()}]:{Colors.RESET}")
                    
                    # Show loading before first output
                    if not event.data or not event.data.text:
                        show_loading(f"Waiting for {agent_name}")
                        loading_shown = True
                
                # Print agent response text in green
                if event.data and event.data.text:
                    # Clear loading if shown
                    if loading_shown:
                        clear_loading()
                        loading_shown = False
                    
                    print(f"{Colors.GREEN}{event.data.text}{Colors.RESET}", end="", flush=True)
            
            # Human approval request
            elif event.type == "request_info":
                if isinstance(event.data, ScriptApprovalRequest):
                    # Clear loading if shown
                    if loading_shown:
                        clear_loading()
                        loading_shown = False
                    
                    print("\n")
                    print("-" * 60)
                    print(f"{Colors.CYAN}{Colors.BOLD}REVIEW REQUIRED{Colors.RESET}")
                    print("-" * 60)
                    print(f"{Colors.GREEN}Generated Script:\n{event.data.generated_script}{Colors.RESET}")
                    print("-" * 60)
                    print(f"{Colors.YELLOW}{event.data.prompt}{Colors.RESET}")
                    
                    pending_requests[event.request_id] = event.data
            
            # Workflow output (final)
            elif event.type == "output":
                # Clear loading if shown
                if loading_shown:
                    clear_loading()
                    loading_shown = False
                
                print("\n")
                print("=" * 60)
                print(f"{Colors.BOLD}{Colors.GREEN}WORKFLOW COMPLETE{Colors.RESET}")
                print("=" * 60)
                
                final_output = event.data

        if pending_requests:
            responses = {}
            for request_id in pending_requests:
                responses[request_id] = input(f"{Colors.CYAN}Your response: {Colors.RESET}").strip()
            print(f"\n{Colors.YELLOW}Continuing workflow...{Colors.RESET}")
            show_loading("Processing")
            loading_shown = True
            stream = workflow.run(stream=True, responses=responses)
        elif final_output is not None:
            with open("podcast.txt", "w", encoding="utf-8") as f:
                f.write(final_output)
            print(f"\n{Colors.GREEN}Script saved to podcast.txt{Colors.RESET}")
            break
        else:
            raise RuntimeError("Workflow ended without an approval request or final output.")
    
    print("\nThank you for using Podcast Application!")


if __name__ == "__main__":
    asyncio.run(main())
