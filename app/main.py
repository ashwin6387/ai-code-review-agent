from app.ingestion.github_cloner import clone_repository
from app.ingestion.file_scanner import scan_repository

from app.parser.ast_parser import parse_python_code
from app.parser.code_chunker import chunk_code

from app.llm.review_agent import review_code
from app.llm.schema_validator import validate_reviews

from app.utils.helpers import read_file
from app.utils.logger import logger


def run_pipeline(repo_url):

    logger.info("Starting AI Code Review Pipeline")

    # Step 1: Clone Repository
    repo_path = clone_repository(repo_url)

    logger.info(f"Repository cloned at: {repo_path}")

    # Step 2: Scan Files
    files = scan_repository(repo_path)

    logger.info(f"Total files found: {len(files)}")

    all_reviews = []

    # Step 3: Process Each File
    for file_path in files:

        logger.info(f"Processing file: {file_path}")

        try:
            # Read code
            code = read_file(file_path)

            # AST Parsing
            parsed_data = parse_python_code(code)

            logger.info(
                f"Functions: {len(parsed_data['functions'])}, "
                f"Classes: {len(parsed_data['classes'])}"
            )

        except Exception as e:
            logger.error(f"AST Parsing Failed: {e}")
            continue

        # Step 4: Chunk Large Files
        chunks = chunk_code(code)

        logger.info(f"Total chunks created: {len(chunks)}")

        # Step 5: Review Each Chunk
        for index, chunk in enumerate(chunks):

            logger.info(f"Reviewing chunk {index + 1}")

            try:
                reviews = review_code(chunk)

                validated_reviews = validate_reviews(reviews)

                # Add file metadata
                for review in validated_reviews:

                    review.file = file_path

                    all_reviews.append(review)

            except Exception as e:
                logger.error(f"LLM Review Failed: {e}")

    logger.info(
        f"Pipeline Completed. Total Reviews Generated: {len(all_reviews)}"
    )

    return all_reviews