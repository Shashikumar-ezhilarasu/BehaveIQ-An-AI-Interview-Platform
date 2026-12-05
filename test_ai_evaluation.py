"""
Quick test script to verify AI evaluation is working correctly.
Run this to test the AI service without going through the full interview flow.
"""
import asyncio
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.services.ai_service import ai_service


async def test_batch_evaluation():
    """Test the batch evaluation with sample Q&A pairs."""
    
    print("=" * 80)
    print("Testing AI Batch Evaluation Service")
    print("=" * 80)
    
    # Sample Q&A pairs (simulating a short interview)
    qa_pairs = [
        {
            "question_id": 1,
            "question_type": "TECHNICAL",
            "question": "Explain the Virtual DOM and how React uses it to optimize rendering.",
            "expected_points": [
                "Virtual DOM is a lightweight copy of the actual DOM",
                "React compares virtual DOM with real DOM (reconciliation)",
                "Only changed elements are updated in real DOM",
                "Improves performance by minimizing DOM manipulations"
            ],
            "answer": "Virtual DOM is a JavaScript representation of the real DOM. React uses it to optimize rendering by comparing the virtual DOM with the actual DOM and only updating the parts that changed. This makes updates faster and more efficient."
        },
        {
            "question_id": 2,
            "question_type": "TECHNICAL",
            "question": "What are the key differences between CSS Grid and Flexbox?",
            "expected_points": [
                "Grid is 2D (rows and columns), Flexbox is 1D",
                "Grid better for complex layouts",
                "Flexbox better for component-level layouts",
                "Different use cases and strengths"
            ],
            "answer": "CSS Grid is for two-dimensional layouts with rows and columns, while Flexbox is for one-dimensional layouts. Grid is better for page-level layouts, and Flexbox is better for aligning items within a component."
        },
        {
            "question_id": 3,
            "question_type": "BEHAVIORAL",
            "question": "Describe a challenging UI/UX problem you solved and your approach.",
            "expected_points": [
                "Clear problem description",
                "Systematic approach",
                "Technical solution",
                "Measurable outcome"
            ],
            "answer": "I worked on a dashboard that was slow to load. I identified that we were loading too much data upfront. I implemented pagination and lazy loading, which reduced initial load time by 60%."
        }
    ]
    
    print(f"\nTesting with {len(qa_pairs)} sample Q&A pairs...")
    print("-" * 80)
    
    try:
        # Call the batch evaluation
        result = await ai_service.evaluate_all_answers_batch(
            role="frontend_engineer",
            qa_pairs=qa_pairs
        )
        
        print("\n✅ EVALUATION SUCCESSFUL!")
        print("=" * 80)
        print(f"\n📊 Overall Scores:")
        print(f"   Technical Score:     {result['technical_score']:.1f}/100")
        print(f"   Behavioral Score:    {result['behavioral_score']:.1f}/100")
        print(f"   Communication Score: {result['communication_score']:.1f}/100")
        print(f"   Overall Score:       {result['overall_score']:.1f}/100")
        
        print(f"\n🎯 Recommendation: {result['recommendation']}")
        print(f"   Confidence: {result['confidence_percentage']:.0f}%")
        
        print(f"\n📝 Summary:")
        print(f"   {result['summary']}")
        
        print(f"\n📋 Individual Question Scores:")
        print("-" * 80)
        for idx, eval_data in enumerate(result['evaluations'], 1):
            print(f"\n   Question {idx}:")
            print(f"   Score: {eval_data['score']:.1f}/100")
            print(f"   Communication: {eval_data['communication_score']:.1f}/100")
            print(f"   Strengths: {', '.join(eval_data['strengths'][:2])}")
            print(f"   Improvements: {', '.join(eval_data['improvements'][:2])}")
        
        print("\n" + "=" * 80)
        print("✅ Test completed successfully!")
        print("=" * 80)
        
        return True
        
    except Exception as e:
        print("\n❌ EVALUATION FAILED!")
        print("=" * 80)
        print(f"Error: {type(e).__name__}: {str(e)}")
        print("\nCheck the logs above for detailed error information.")
        print("=" * 80)
        return False


if __name__ == "__main__":
    print("\n🚀 Starting AI Service Test...\n")
    
    # Run the async test
    success = asyncio.run(test_batch_evaluation())
    
    # Exit with appropriate code
    sys.exit(0 if success else 1)
