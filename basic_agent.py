import asyncio
from spade.agent import Agent
from spade.behaviour import OneShotBehaviour

class BasicAgent(Agent):
    class HelloWorldBehaviour(OneShotBehaviour):
        async def run(self):
            print("Hello, I'm a basic SPADE agent!")

    async def setup(self):
        print("Agent starting...")
        self.add_behaviour(self.HelloWorldBehaviour())
    
async def main():
    agent = BasicAgent("lordares@xmpp.jp", "Akpemada@108601")
    await agent.start()
    print("Agent started successfully.")
    await asyncio.sleep(5)  
    await agent.stop()
    
if __name__ == "__main__":
    asyncio.run(main())