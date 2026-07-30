import unittest

from src.orchestrator import SDLCOrchestrator


class SDLCOrchestratorTests(unittest.TestCase):
    def test_start_workflow_generates_business_questions(self):
        orchestrator = SDLCOrchestrator()
        state = orchestrator.start_workflow("Automate invoice approval")

        self.assertEqual(state["status"], "business_analysis")
        self.assertEqual(len(state["business_questions"]), 3)
        self.assertIn("process", state["business_questions"][0].lower())

    def test_confirmation_moves_to_requirement_documents(self):
        orchestrator = SDLCOrchestrator()
        state = orchestrator.start_workflow("Automate invoice approval")
        confirmed = orchestrator.confirm_business_context(state, "confirmed")

        self.assertEqual(confirmed["status"], "requirements_ready")
        self.assertIn("BRD", confirmed["artifacts"])
        self.assertIn("development_plan", confirmed["artifacts"])

    def test_feedback_loop_can_request_rework(self):
        orchestrator = SDLCOrchestrator()
        state = orchestrator.start_workflow("Automate invoice approval")
        revised = orchestrator.confirm_business_context(state, "needs more detail")

        self.assertEqual(revised["status"], "business_analysis")
        self.assertEqual(revised["feedback_log"][-1]["type"], "business_context")

    def test_start_workflow_initializes_chat_messages(self):
        orchestrator = SDLCOrchestrator()
        state = orchestrator.start_workflow("Automate invoice approval")

        self.assertIn("messages", state)
        self.assertTrue(state["messages"])

    def test_complete_flow_reaches_go_live(self):
        orchestrator = SDLCOrchestrator()
        state = orchestrator.start_workflow("Automate invoice approval")
        state = orchestrator.confirm_business_context(state, "confirmed")
        state = orchestrator.approve_solution_design(state, "approved")
        state = orchestrator.confirm_test_cases(state, "approved")
        state = orchestrator.trigger_go_live(state)

        self.assertEqual(state["status"], "go_live")
        self.assertIn("go_live_checklist", state["artifacts"])


if __name__ == "__main__":
    unittest.main()
