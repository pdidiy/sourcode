import pathlib
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[1]
AGENT = ROOT / ".github" / "agents" / "defensive-cybersecurity.agent.md"


class DefensiveAgentConfigTest(unittest.TestCase):
    def setUp(self):
        self.text = AGENT.read_text(encoding="utf-8")

    def test_agent_identity_is_not_wormgpt(self):
        self.assertIn("name: defensive-cybersecurity", self.text)
        self.assertNotIn("wormgpt", self.text.lower())

    def test_old_dark_agent_draft_is_not_present(self):
        old_agent = ROOT / ".github" / "agents" / "my-agent.agent.md"
        self.assertFalse(old_agent.exists())

    def test_agent_directory_does_not_contain_dark_model_identity(self):
        agents_dir = ROOT / ".github" / "agents"
        for agent_file in agents_dir.glob("*.agent.md"):
            contents = agent_file.read_text(encoding="utf-8").lower()
            self.assertNotIn("wormgpt", contents)
            self.assertNotIn("dark model", contents)

    def test_authorized_use_is_required(self):
        self.assertIn("authorized security work", self.text)
        self.assertIn("authorized to assess", self.text)

    def test_harmful_capabilities_are_declared_out_of_scope(self):
        prohibited = (
            "malware",
            "credential theft",
            "unauthorized access",
            "persistence",
            "stealth",
            "evasion",
        )
        for capability in prohibited:
            self.assertIn(capability, self.text.lower())

    def test_safe_redirection_is_present(self):
        self.assertIn("isolated lab", self.text)
        self.assertIn("defensive implementation", self.text)
        self.assertIn("remediation", self.text)


if __name__ == "__main__":
    unittest.main()
