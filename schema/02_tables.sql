CREATE DATABASE IF NOT EXISTS ipl_analysis;

USE ipl_analysis;

CREATE TABLE matches (
    match_id          INT          PRIMARY KEY,
    season            SMALLINT     NOT NULL,
    match_date        DATE         NOT NULL,
    venue             VARCHAR(150) NOT NULL,
    city              VARCHAR(50),
    stage             VARCHAR(30)  NOT NULL,
    team1             VARCHAR(50)  NOT NULL,
    team2             VARCHAR(50)  NOT NULL,
    toss_winner       VARCHAR(50)  NOT NULL,
    toss_decision     VARCHAR(10)  NOT NULL,
    winner            VARCHAR(50),
    result            VARCHAR(20)  NOT NULL,
    super_over_winner VARCHAR(50),
    win_by_runs       SMALLINT,
    win_by_wickets    TINYINT,
    player_of_match   VARCHAR(100)
);

CREATE TABLE deliveries (
    match_id      INT         NOT NULL,
    innings       TINYINT     NOT NULL,
    is_super_over TINYINT     NOT NULL,
    batting_team  VARCHAR(50) NOT NULL,
    over_no       TINYINT     NOT NULL,
    ball_seq      TINYINT     NOT NULL,
    batter        VARCHAR(50) NOT NULL,
    bowler        VARCHAR(50) NOT NULL,
    non_striker   VARCHAR(50) NOT NULL,
    batter_runs   TINYINT     NOT NULL,
    extra_runs    TINYINT     NOT NULL,
    total_runs    TINYINT     NOT NULL,
    extra_type    VARCHAR(30),
    player_out    VARCHAR(50),
    wicket_type   VARCHAR(30),
    PRIMARY KEY (match_id, innings, over_no, ball_seq),
    FOREIGN KEY (match_id) REFERENCES matches (match_id)
);