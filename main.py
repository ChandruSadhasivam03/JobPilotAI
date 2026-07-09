from pathlib import Path

from app.config.settings import Settings

from app.core.exceptions import *

from app.core.logger import logger

from app.exceptions.custom_exceptions import SkillFileNotFoundError

from app.parser.pdf_reader import PDFReader

from app.services.resume_service import ResumeService

def banner() -> None:
    print("=" * 60)
    print(Settings.APP_NAME)
    print(f"Version : {Settings.VERSION}")
    print(f"Author  : {Settings.AUTHOR}")
    print("=" * 60)


def main():
    banner()
    resume_path = Path("resumes") / "Resume.pdf"

    try:

        text = PDFReader.extract_text(resume_path)

        logger.info(f"Characters extracted : {len(text)}")

        resume = ResumeService.parse_resume(text)

        print(resume)


    except ResumeNotFoundError as e:

        logger.error(e)

        print(f"\n❌ {e}")

    except ResumeParseError as e:
        logger.error(e)
        print(f"❌ {e}")

    except FileNotFoundError as e:
        logger.error("skills.json file not found.")
        raise SkillFileNotFoundError(
            "skills.json is missing."
        ) from e

if __name__ == "__main__":
    main()

