from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Float
from sqlalchemy.orm import declarative_base, relationship
from datetime import datetime


Base = declarative_base()


class Player(Base):

    __tablename__ = "players"

    id = Column(Integer, primary_key=True)

    vlr_id = Column(Integer, unique=True, index=True)

    ign = Column(String, index=True)

    real_name = Column(String)

    country = Column(String)

    current_team = Column(String)

    current_team_id = Column(Integer)

    rating = Column(Float)

    metric_score = Column(Float)

    valuation = Column(Float)

    team_multiplier = Column(Float)

    updated_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    contracts = relationship(
        "Contract",
        back_populates="player"
    )

    roster_entries = relationship(
        "TeamRosterPlayer",
        back_populates="player"
    )



class Contract(Base):

    __tablename__ = "contracts"


    id = Column(
        Integer,
        primary_key=True
    )


    player_id = Column(
        Integer,
        ForeignKey("players.id")
    )


    official_handle = Column(String)

    team = Column(String)

    league = Column(String)

    role = Column(String)

    legal_first_name = Column(String)

    legal_family_name = Column(String)

    contract_end = Column(String)

    resident_status = Column(String)

    roster_status = Column(String)

    team_tag = Column(String)

    team_contact_information = Column(String)


    updated_at = Column(
        DateTime,
        default=datetime.utcnow
    )


    player = relationship(
        "Player",
        back_populates="contracts"
    )



class PlayerSnapshot(Base):

    __tablename__ = "player_snapshots"


    id = Column(
        Integer,
        primary_key=True
    )


    player_id = Column(
        Integer,
        ForeignKey("players.id")
    )


    ign = Column(String)

    team = Column(String)

    country = Column(String)


    timestamp = Column(
        DateTime,
        default=datetime.utcnow
    )



class TeamRoster(Base):

    __tablename__ = "team_rosters"


    id = Column(
        Integer,
        primary_key=True
    )


    name = Column(
        String,
        default="My Team"
    )


    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )


    players = relationship(
        "TeamRosterPlayer",
        back_populates="roster",
        cascade="all, delete"
    )



class TeamRosterPlayer(Base):

    __tablename__ = "team_roster_players"


    id = Column(
        Integer,
        primary_key=True
    )


    roster_id = Column(
        Integer,
        ForeignKey("team_rosters.id")
    )


    player_id = Column(
        Integer,
        ForeignKey("players.id")
    )


    valuation = Column(
        Float
    )


    role = Column(
        String,
        nullable=True
    )


    roster = relationship(
        "TeamRoster",
        back_populates="players"
    )


    player = relationship(
        "Player",
        back_populates="roster_entries"
    )