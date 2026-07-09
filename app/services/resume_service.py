import re

from app.models.resume import Resume
from app.utils.text_processor import TextProcessor
from app.services.skill_service import SkillService



class ResumeService:

    @staticmethod
    def parse_resume(text: str) -> Resume:

        resume = Resume()

        # Name needs original formatting
        resume.name = ResumeService.extract_name(text)

        # Normalize remaining text
        clean_text = TextProcessor.normalize_text(text)

        ResumeService.populate_resume(resume, clean_text)
        ResumeService.populate_social_links(resume, clean_text)
        ResumeService.populate_sections(resume, clean_text)

        return resume

    @staticmethod
    def populate_resume(resume: Resume, text: str):

        resume.email = ResumeService.extract_email(text)
        resume.phone = ResumeService.extract_phone(text)



    @staticmethod
    def populate_social_links(resume: Resume, text: str):

        resume.linkedin = ResumeService.extract_linkedin(text)
        resume.github = ResumeService.extract_github(text)

    @staticmethod
    def populate_sections(resume: Resume, text: str):

        resume.skills = SkillService.extract_skills(text)
        resume.education = ResumeService.extract_education(text)
        resume.experience = ResumeService.extract_experience(text)
        resume.certifications = ResumeService.extract_certifications(text)


    @staticmethod
    def extract_email(text: str) -> str:
        pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"

        match = re.search(pattern, text)

        if match:
            return match.group()

        return ""

    @staticmethod
    def extract_phone(text: str) -> str:
        pattern = r"(\+91[-\s]?)?[6-9]\d{9}"

        match = re.search(pattern, text)

        if match:
            return match.group()

        return ""

    @staticmethod
    def extract_name(text: str) -> str:
        lines = text.splitlines()

        for line in lines:
            line = line.strip()

            if line and len(line.split()) >= 2:
                return line

        return ""


    @staticmethod
    def extract_linkedin(text: str) -> str:

        pattern = (
            r"(https?://)?"
            r"(www\.)?"
            r"linkedin\.com/in/[A-Za-z0-9_-]+/?"
        )

        match = re.search(pattern, text, re.IGNORECASE)

        if match:
            return match.group()

        return ""

    @staticmethod
    def extract_github(text: str) -> str:
        return ""


    @staticmethod
    def extract_education(text: str) -> list[str]:
        return []

    @staticmethod
    def extract_experience(text: str) -> list[str]:
        return []

    @staticmethod
    def extract_certifications(text: str) -> list[str]:
        return []