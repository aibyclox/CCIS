from sqlalchemy import Column, String, Integer, Float, DateTime, ForeignKey, Text, JSON
from sqlalchemy.orm import relationship
from datetime import datetime, timezone

def utc_now():
    return datetime.now(timezone.utc)
from app.database.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(String(50), primary_key=True, index=True)
    username = Column(String(100), nullable=False)
    role = Column(String(100), nullable=False)
    department = Column(String(100), nullable=False)
    typical_login_start = Column(String(10), default="09:00")
    typical_login_end = Column(String(10), default="18:00")
    risk_baseline = Column(Float, default=10.0)
    created_at = Column(DateTime, default=utc_now)

    # Relationships
    sessions = relationship("Session", back_populates="user", cascade="all, delete-orphan")
    events = relationship("Event", back_populates="user", cascade="all, delete-orphan")
    profile = relationship("BehavioralProfile", back_populates="user", uselist=False, cascade="all, delete-orphan")


class Session(Base):
    __tablename__ = "sessions"

    id = Column(String(100), primary_key=True, index=True)
    user_id = Column(String(50), ForeignKey("users.id"), nullable=False, index=True)
    start_time = Column(DateTime, default=utc_now)
    end_time = Column(DateTime, nullable=True)
    authentication_status = Column(String(50), default="VALID")  # VALID, INVALID, STEP_UP_REQUIRED
    behavioral_score = Column(Float, default=0.0)       # 0 = identical to normal, 100 = completely anomalous
    contradiction_score = Column(Float, default=0.0)    # Primary CCIS metric (0-100)
    anomaly_score = Column(Float, default=0.0)          # Baseline Isolation Forest (0-100)
    risk_score = Column(Float, default=0.0)             # Overall weighted risk (0-100)
    risk_level = Column(String(20), default="LOW")      # LOW, MEDIUM, HIGH, CRITICAL
    hypothesis = Column(String(200), default="Legitimate normal activity")
    confidence = Column(Float, default=0.0)
    status = Column(String(50), default="ACTIVE")       # ACTIVE, COMPLETED, FLAGGED, TERMINATED

    # Relationships
    user = relationship("User", back_populates="sessions")
    events = relationship("Event", back_populates="session", cascade="all, delete-orphan")
    analysis = relationship("AnalysisResult", back_populates="session", uselist=False, cascade="all, delete-orphan")


class Event(Base):
    __tablename__ = "events"

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    user_id = Column(String(50), ForeignKey("users.id"), nullable=False, index=True)
    session_id = Column(String(100), ForeignKey("sessions.id"), nullable=False, index=True)
    timestamp = Column(DateTime, default=utc_now, index=True)
    action = Column(String(100), nullable=False)
    application = Column(String(100), nullable=False)
    resource = Column(String(200), nullable=False)
    device = Column(String(100), default="DEV-WORKSTATION-01")
    location_category = Column(String(100), default="OFFICE_INTERNAL")  # OFFICE_INTERNAL, VPN_REMOTE, UNUSUAL_EXTERNAL
    privilege_level = Column(Integer, default=1)  # 1=USER, 2=ELEVATED, 3=ADMIN/ROOT
    data_volume = Column(Float, default=1.0)      # Megabytes
    event_risk = Column(Float, default=5.0)       # Local risk
    created_at = Column(DateTime, default=utc_now)

    # Relationships
    user = relationship("User", back_populates="events")
    session = relationship("Session", back_populates="events")


class BehavioralProfile(Base):
    __tablename__ = "behavioral_profiles"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(String(50), ForeignKey("users.id"), unique=True, nullable=False)
    common_applications = Column(JSON, default=dict)   # {app: frequency}
    common_resources = Column(JSON, default=dict)      # {resource: frequency}
    common_actions = Column(JSON, default=dict)        # {action: frequency}
    common_sequences = Column(JSON, default=list)      # [["LOGIN", "VS_CODE", ...], ...]
    login_time_distribution = Column(JSON, default=dict)  # {"start_hour": 9, "end_hour": 18, "peak_hours": [9, 10, 14, 15]}
    session_duration_distribution = Column(JSON, default=dict) # {"mean_minutes": 120, "std_minutes": 30}
    privilege_patterns = Column(JSON, default=dict)    # {privilege_level: percentage}
    device_patterns = Column(JSON, default=dict)       # {device_name: percentage}
    updated_at = Column(DateTime, default=utc_now)

    # Relationships
    user = relationship("User", back_populates="profile")


class AnalysisResult(Base):
    __tablename__ = "analysis_results"

    id = Column(Integer, primary_key=True, autoincrement=True)
    session_id = Column(String(100), ForeignKey("sessions.id"), unique=True, nullable=False)
    sequence_score = Column(Float, default=0.0)
    application_deviation = Column(Float, default=0.0)
    resource_deviation = Column(Float, default=0.0)
    action_deviation = Column(Float, default=0.0)
    temporal_deviation = Column(Float, default=0.0)
    privilege_deviation = Column(Float, default=0.0)
    context_deviation = Column(Float, default=0.0)
    contradiction_score = Column(Float, default=0.0)
    hypothesis_probabilities = Column(JSON, default=dict)  # {hypothesis_name: probability}
    counterfactual_result = Column(JSON, default=dict)     # {original_seq, counterfactual_seq, delta, high_contributing_events}
    recommendation = Column(JSON, default=dict)            # {action, severity, rationale, automated_action_taken}
    explanation = Column(JSON, default=list)               # [string reasons]
    created_at = Column(DateTime, default=utc_now)

    # Relationships
    session = relationship("Session", back_populates="analysis")

