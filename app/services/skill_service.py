import json
import re
from app.config.settings import Settings
from app.models.skills import Skill
from app.core.logger import logger
from app.exceptions.skill_exceptions import SkillFileNotFoundError


class SkillService:
    """
    Service responsible for loading skills and extracting
    matching skills from resume text.
    """

    _skills_cache: list[Skill] | None = None

    @classmethod
    def load_skills(cls) -> list[Skill]:
        """
        Loads skills from skills.json.

        Returns:
            list[Skill]: List of skills loaded from skills.json.

        Raises:
            FileNotFoundError: If skills.json is missing.
            json.JSONDecodeError: If JSON is invalid.
        """

        if cls._skills_cache is not None:
            return cls._skills_cache

        try:
            logger.info(f"Loading skills from: {Settings.SKILLS_FILE}")

            with open(Settings.SKILLS_FILE, "r", encoding="utf-8") as file:
                cls._skills_cache = json.load(file)

            logger.info(f"{len(cls._skills_cache)} skills loaded successfully.")

            return cls._skills_cache


        except FileNotFoundError as e:

            logger.exception("skills.json file not found.")

            raise SkillFileNotFoundError(

                "Unable to locate skills.json"

            ) from e


        except json.JSONDecodeError as e:
            logger.exception(f"Invalid JSON format: {e}")
            raise

    @classmethod
    def extract_skills(cls, text: str) -> list[str]:
        """
        Extract skills from resume text.

        Args:
            text (str): Resume text.

        Returns:
            list[str]: Extracted skills.
        """

        skills = cls.load_skills()

        found_skills = []

        resume_text = text.lower()

        for skill in skills:

            skill_name = skill["name"]

            aliases = skill.get("aliases", [])

            search_terms = [skill_name] + aliases

            for term in search_terms:

                pattern = r"\b" + re.escape(term.lower()) + r"\b"

                if re.search(pattern, resume_text):
                    found_skills.append(skill_name)
                    break

        # Remove duplicates while preserving order
        return list(dict.fromkeys(found_skills))