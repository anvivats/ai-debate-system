"""AI vs AI Debate: Groq's Llama vs Google Gemini"""
from agents import ProAgent, ConAgent, Moderator, Judge


def run_debate(topic: str):
    """Run a full debate on given topic"""
    
    print(f"\n{'='*70}")
    print(f"🤖 AI MODEL BATTLE: Groq vs Google Gemini")
    print(f"{'='*70}")
    print(f"💪 Pro Side: Groq (Llama 3.1 8B)")
    print(f"💪 Con Side: Google (Gemini 2.5 Flash)")
    print(f"⚖️  Judge: Groq (Llama 3.1 8B)")
    print(f"\n📋 Topic: {topic}")
    print(f"{'='*70}\n")
    
    # Initialize agents
    print("Initializing AI models...")
    try:
        pro = ProAgent()
        con = ConAgent()
        moderator = Moderator(topic=topic, max_rounds=4)
        judge = Judge()
        print("✓ All models ready\n")
    except Exception as e:
        print(f"❌ Error initializing agents: {e}")
        print("\n💡 Tip: Make sure your .env file has valid API keys!")
        return
    
    # Round 1: Pro opening
    print("📍 Round 1: Pro (Groq)")
    print("-" * 70)
    try:
        pro_opening = pro.opening_argument(topic)
        moderator.add_argument("Pro", pro_opening.model_dump())
        print(f"💡 CLAIM: {pro_opening.main_claim}")
        for i, point in enumerate(pro_opening.supporting_points, 1):
            print(f"   {i}. {point}")
        print(f"🎯 {pro_opening.conclusion}\n")
    except Exception as e:
        error_msg = str(e)
        if "cannot provide" in error_msg.lower() or "discriminat" in error_msg.lower():
            print(f"⚠️  The AI model refused to debate this topic due to ethical concerns.")
            print(f"💡 Try a different topic that doesn't promote harm or discrimination.\n")
            print("Suggested topics:")
            print("  • Remote work is better than office work")
            print("  • Social media does more harm than good")
            print("  • Nuclear energy is necessary for climate change")
            print("  • Space exploration is worth the investment")
        else:
            print(f"❌ Error in Pro opening: {e}")
        return
    
    # Round 2: Con opening
    print("📍 Round 2: Con (Gemini)")
    print("-" * 70)
    try:
        con_opening = con.opening_argument(topic, pro_opening.main_claim)
        moderator.add_argument("Con", con_opening.model_dump())
        print(f"💡 CLAIM: {con_opening.main_claim}")
        for i, point in enumerate(con_opening.supporting_points, 1):
            print(f"   {i}. {point}")
        print(f"🎯 {con_opening.conclusion}\n")
    except Exception as e:
        print(f"❌ Error in Con opening: {e}")
        return
    
    # Round 3: Pro rebuttal
    print("📍 Round 3: Pro Rebuttal (Groq)")
    print("-" * 70)
    try:
        pro_rebuttal = pro.rebuttal(
            topic,
            con_opening.main_claim,
            moderator.get_history_text()
        )
        moderator.add_argument("Pro", pro_rebuttal.model_dump())
        print(f"💡 CLAIM: {pro_rebuttal.main_claim}")
        for i, point in enumerate(pro_rebuttal.supporting_points, 1):
            print(f"   {i}. {point}")
        print(f"🎯 {pro_rebuttal.conclusion}\n")
    except Exception as e:
        print(f"❌ Error in Pro rebuttal: {e}")
        return
    
    # Round 4: Con final rebuttal
    print("📍 Round 4: Con Rebuttal (Gemini)")
    print("-" * 70)
    try:
        con_rebuttal = con.rebuttal(
            topic,
            pro_rebuttal.main_claim,
            moderator.get_history_text()
        )
        moderator.add_argument("Con", con_rebuttal.model_dump())
        print(f"💡 CLAIM: {con_rebuttal.main_claim}")
        for i, point in enumerate(con_rebuttal.supporting_points, 1):
            print(f"   {i}. {point}")
        print(f"🎯 {con_rebuttal.conclusion}\n")
    except Exception as e:
        print(f"❌ Error in Con rebuttal: {e}")
        return
    
    # Judge's decision
    print("📍 Judge's Decision (Groq)")
    print("=" * 70)
    try:
        judgment = judge.evaluate(topic, moderator.state.history)
        print(f"\n🏆 WINNER: {judgment.winner}\n")
        print(f"📊 SCORES:")
        print(f"   Pro (Groq):   {judgment.pro_score}/10 {'⭐' * judgment.pro_score}")
        print(f"   Con (Gemini): {judgment.con_score}/10 {'⭐' * judgment.con_score}\n")
        print(f"💭 REASONING:\n{judgment.reasoning}\n")
        print("=" * 70)
    except Exception as e:
        print(f"❌ Error in judging: {e}")
        return


if __name__ == "__main__":
    print("\n🎭 AI MODEL BATTLE DEBATE SYSTEM")
    print("Built with LangChain | Groq vs Google Gemini")
    print("=" * 70)
    
    # Get topic from user
    print("\n💬 Enter your debate topic:")
    print("⚠️  Note: AI will refuse topics promoting harm or discrimination")
    topic = input("\nTopic: ").strip()
    
    # Validate input
    while not topic:
        print("⚠️  Topic cannot be empty. Please enter a topic:")
        topic = input("Topic: ").strip()
    
    run_debate(topic)
    
    print("\n✅ Debate complete!\n")
