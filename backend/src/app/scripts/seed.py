"""Seed script for development data. Run with: python -m app.scripts.seed"""
import asyncio
from datetime import date, timedelta

from sqlalchemy import select

from app.core.database import async_session, engine
from app.models import (
    Base,
    Epic,
    EpicStatus,
    Initiative,
    InitiativeStatus,
    Project,
    ProjectStatus,
    Sprint,
    SprintStatus,
    SprintStory,
    Story,
    StoryPriority,
    StoryStatus,
    Task,
    TaskStatus,
    User,
    UserProjectAssignment,
    UserRole,
)
from app.services.auth_service import set_password


async def seed():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with async_session() as db:
        # Check if already seeded
        result = await db.execute(select(Project))
        if result.scalars().first():
            print("Database already seeded — skipping.")
            return

        # --- Users (get or create MM) ---
        result = await db.execute(select(User).where(User.email == "MM"))
        admin = result.scalar_one_or_none()
        if not admin:
            admin = User(name="MM", email="MM", password_hash="n/a", role=UserRole.ADMIN)
            db.add(admin)

        chief_pm = User(name="Chief PM", email="chief@example.com", password_hash="n/a", role=UserRole.CHIEF_PM)
        dev = User(name="Dev User", email="dev@example.com", password_hash="n/a", role=UserRole.DEVELOPER)
        db.add_all([chief_pm, dev])
        await db.flush()

        # Register passwords
        set_password("MM", "password")
        set_password("chief@example.com", "password")
        set_password("dev@example.com", "password")

        # --- Projects ---
        p1 = Project(name="Agency Alpha", agency="DoD", contract_number="FA8702-24-C-0001", status=ProjectStatus.ACTIVE)
        p2 = Project(name="Agency Beta", agency="DHS", contract_number="70CDCR24C00000001", status=ProjectStatus.ACTIVE)
        db.add_all([p1, p2])
        await db.flush()

        # --- Assignments ---
        db.add_all([
            UserProjectAssignment(user_id=admin.id, project_id=p1.id),
            UserProjectAssignment(user_id=admin.id, project_id=p2.id),
            UserProjectAssignment(user_id=chief_pm.id, project_id=p1.id),
            UserProjectAssignment(user_id=chief_pm.id, project_id=p2.id),
            UserProjectAssignment(user_id=dev.id, project_id=p1.id),
        ])
        await db.flush()

        # --- Initiatives ---
        init1 = Initiative(
            project_id=p1.id, title="Enterprise Data Management",
            description="Establish enterprise-wide data governance and management capabilities",
            status=InitiativeStatus.ACTIVE, owner_id=chief_pm.id,
            kpis={"data_quality_score": 95, "migration_completeness": 100},
            start_date=date.today() - timedelta(days=30), target_date=date.today() + timedelta(days=150),
        )
        init2 = Initiative(
            project_id=p2.id, title="Cloud Migration",
            description="Migrate legacy systems to cloud infrastructure",
            status=InitiativeStatus.ACTIVE, owner_id=chief_pm.id,
            start_date=date.today() - timedelta(days=15), target_date=date.today() + timedelta(days=120),
        )
        db.add_all([init1, init2])
        await db.flush()

        # --- Epics ---
        epic1 = Epic(
            initiative_id=init1.id, title="IAM for Platform Alpha",
            description="Establish Identity and Access Management",
            status=EpicStatus.ACTIVE, owner_id=dev.id,
            acceptance_criteria=["SSO configured", "MFA enforced", "Audit logs enabled"],
            start_date=date.today() - timedelta(days=20), target_date=date.today() + timedelta(days=40),
        )
        epic2 = Epic(
            initiative_id=init1.id, title="Data Pipeline Setup",
            description="Build ETL pipelines for data ingestion",
            status=EpicStatus.DRAFT, owner_id=dev.id,
        )
        epic3 = Epic(
            initiative_id=init2.id, title="Infrastructure as Code",
            description="Terraform modules for all cloud resources",
            status=EpicStatus.ACTIVE,
        )
        db.add_all([epic1, epic2, epic3])
        await db.flush()

        # --- Stories ---
        stories_data = [
            (epic1.id, "Configure SSO with enterprise IdP", StoryStatus.IN_PROGRESS, StoryPriority.HIGH, 8),
            (epic1.id, "Implement MFA enforcement", StoryStatus.TODO, StoryPriority.HIGH, 5),
            (epic1.id, "Set up IAM audit logging", StoryStatus.BACKLOG, StoryPriority.MEDIUM, 3),
            (epic1.id, "Self-service password reset", StoryStatus.DONE, StoryPriority.LOW, 3),
            (epic3.id, "VPC and networking modules", StoryStatus.IN_PROGRESS, StoryPriority.CRITICAL, 8),
            (epic3.id, "ECS cluster Terraform module", StoryStatus.TODO, StoryPriority.HIGH, 5),
        ]
        story_objs = []
        for epic_id, title, status, priority, points in stories_data:
            s = Story(epic_id=epic_id, title=title, status=status, priority=priority,
                      story_points=points, assignee_id=dev.id)
            story_objs.append(s)
        db.add_all(story_objs)
        await db.flush()

        # --- Tasks ---
        tasks_data = [
            (story_objs[0].id, "Research IdP SAML config", TaskStatus.DONE, 4, 4),
            (story_objs[0].id, "Implement SAML callback handler", TaskStatus.IN_PROGRESS, 8, 3),
            (story_objs[0].id, "Write integration tests", TaskStatus.TODO, 4, None),
            (story_objs[1].id, "Evaluate MFA providers", TaskStatus.TODO, 2, None),
            (story_objs[4].id, "Design VPC CIDR scheme", TaskStatus.DONE, 2, 2),
            (story_objs[4].id, "Write Terraform VPC module", TaskStatus.IN_PROGRESS, 6, 2),
        ]
        for story_id, title, status, est, actual in tasks_data:
            t = Task(story_id=story_id, title=title, status=status,
                     assignee_id=dev.id, estimated_hours=est, actual_hours=actual)
            db.add(t)
        await db.flush()

        # --- Sprints ---
        today = date.today()
        sprint1 = Sprint(
            project_id=p1.id, name="Sprint 1",
            goal="Complete SSO and begin MFA",
            start_date=today - timedelta(days=14), end_date=today,
            status=SprintStatus.COMPLETED, velocity=11, planned_points=16, completed_points=11,
        )
        sprint2 = Sprint(
            project_id=p1.id, name="Sprint 2",
            goal="Finish MFA and audit logging",
            start_date=today, end_date=today + timedelta(days=14),
            status=SprintStatus.ACTIVE, planned_points=16,
        )
        db.add_all([sprint1, sprint2])
        await db.flush()

        # Assign stories to sprints
        db.add_all([
            SprintStory(sprint_id=sprint1.id, story_id=story_objs[0].id),
            SprintStory(sprint_id=sprint1.id, story_id=story_objs[3].id),
            SprintStory(sprint_id=sprint2.id, story_id=story_objs[0].id),
            SprintStory(sprint_id=sprint2.id, story_id=story_objs[1].id),
            SprintStory(sprint_id=sprint2.id, story_id=story_objs[2].id),
        ])

        await db.commit()
        print("Seed data created successfully!")
        print("  Admin: MM / password")
        print("  Chief PM: chief@example.com / password")
        print("  Developer: dev@example.com / password")


if __name__ == "__main__":
    asyncio.run(seed())
