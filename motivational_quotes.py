#!/usr/bin/env python3
"""
Motivational Quotes Generator
Generates inspirational quotes based on a theme using ChatGPT (GPT-4).
"""

import os
import sys
from dotenv import load_dotenv
from openai import OpenAI


def get_user_theme():
    """Prompt user to enter a theme for the motivational quote."""
    print("\n" + "="*60)
    print("🌟 Motivational Quotes Generator 🌟")
    print("="*60)
    theme = input("\nEnter a theme for your motivational quote (e.g., 'success', 'perseverance', 'courage'): ").strip()
    
    if not theme:
        print("⚠️  No theme entered. Using default theme: 'inspiration'")
        theme = "inspiration"
    
    return theme


def generate_quote(theme, api_key):
    """Generate a motivational quote using GPT-4 based on the given theme."""
    try:
        client = OpenAI(api_key=api_key)
        
        prompt = f"""Generate a motivational quote about {theme}. 
The quote should be:
- Inspiring and uplifting
- Concise (2-3 sentences maximum)
- Personal and relatable
- Include a brief explanation of why this quote is meaningful

Format your response as:
QUOTE: [the actual quote]
WHY IT MATTERS: [brief explanation]"""
        
        print(f"\n✨ Generating a motivational quote about '{theme}'...")
        print("-" * 60)
        
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {
                    "role": "system",
                    "content": "You are a motivational speaker and writer who creates inspiring, meaningful quotes that uplift and encourage people."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.8,
            max_tokens=300
        )
        
        quote_text = response.choices[0].message.content.strip()
        return quote_text
        
    except Exception as e:
        print(f"\n❌ Error generating quote: {str(e)}")
        if "api_key" in str(e).lower() or "authentication" in str(e).lower():
            print("\n💡 Tip: Make sure your OPENAI_API_KEY is set correctly in the .env file.")
        elif "model" in str(e).lower() or "404" in str(e):
            print("\n💡 Tip: The model may not be available. Try using 'gpt-4o' or 'gpt-3.5-turbo' instead.")
        return None


def main():
    """Main function to run the motivational quotes generator."""
    # Load environment variables from .env file
    load_dotenv()
    
    # Get API key from environment variable (loaded from .env file)
    api_key = os.getenv("OPENAI_API_KEY")
    
    if not api_key:
        print("\n❌ Error: OPENAI_API_KEY not found.")
        print("\nPlease add your OpenAI API key to the .env file:")
        print("  OPENAI_API_KEY=your-api-key-here")
        sys.exit(1)
    
    # Get theme from user
    theme = get_user_theme()
    
    # Generate quote
    quote = generate_quote(theme, api_key)
    
    if quote:
        print("\n" + quote)
        print("\n" + "="*60)
        
        # Ask if user wants another quote
        while True:
            another = input("\nWould you like to generate another quote? (yes/no): ").strip().lower()
            if another in ['yes', 'y']:
                theme = get_user_theme()
                quote = generate_quote(theme, api_key)
                if quote:
                    print("\n" + quote)
                    print("\n" + "="*60)
            elif another in ['no', 'n']:
                print("\n🙏 Thank you for using the Motivational Quotes Generator!")
                print("Keep inspiring and stay motivated! 💪\n")
                break
            else:
                print("Please enter 'yes' or 'no'.")


if __name__ == "__main__":
    main()

