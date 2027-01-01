DROP TABLE IF EXISTS bids;
DROP TABLE IF EXISTS auctions;

CREATE TABLE auctions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT NOT NULL,
    starting_bid REAL NOT NULL,
    end_datetime TEXT NOT NULL,
    category TEXT DEFAULT 'Övrigt',
    likes INTEGER DEFAULT 0,
    dislikes INTEGER DEFAULT 0,
    is_demo INTEGER DEFAULT 0  -- exempelauktioner startas om när de tar slut
);

CREATE TABLE bids (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    auction_id INTEGER NOT NULL,
    bidder TEXT NOT NULL,
    amount REAL NOT NULL,
    created_at TEXT NOT NULL
);

-- Exempelauktioner. Den sista är redan avslutad och visas under Avslutade.
INSERT INTO auctions (title, description, starting_bid, end_datetime, category, likes, is_demo)
VALUES
    ('Iphone 13', 'Fint skick', 2000, strftime('%Y-%m-%dT%H:%M', 'now', 'localtime', '+2 days'), 'Elektronik', 3, 1),
    ('Lego', 'Lego, byggt och använt. Originalkartong, alla delar och beskrivning finns', 300, strftime('%Y-%m-%dT%H:%M', 'now', 'localtime', '+4 days'), 'Samlarprylar', 5, 1),
    ('Fiskespö', 'Fint fiskespö', 100, strftime('%Y-%m-%dT%H:%M', 'now', 'localtime', '+6 days'), 'Sport & Fritid', 1, 1),
    ('Klänning', 'Fin sommarklänning', 200, strftime('%Y-%m-%dT%H:%M', 'now', 'localtime', '+8 days'), 'Kläder & Accessoarer', 2, 1),
    ('E-type skiva', 'Signerad skiva av E-type', 200, strftime('%Y-%m-%dT%H:%M', 'now', 'localtime', '+10 days'), 'Samlarprylar', 4, 1),
    ('Bilstereo', 'Bilstereo med aux-ingång', 50, strftime('%Y-%m-%dT%H:%M', 'now', 'localtime', '+12 days'), 'Elektronik', 0, 1),
    ('Byxor', 'Fina jeans från Lee', 200, strftime('%Y-%m-%dT%H:%M', 'now', 'localtime', '+14 days'), 'Kläder & Accessoarer', 1, 1),
    ('Mjukiskatt', 'Fin mjukiskatt', 20, strftime('%Y-%m-%dT%H:%M', 'now', 'localtime', '-1 days'), 'Övrigt', 2, 0);

INSERT INTO bids (auction_id, bidder, amount, created_at)
VALUES
    (1, 'Anna', 2100, strftime('%Y-%m-%dT%H:%M:%S', 'now', 'localtime', '-3 hours')),
    (2, 'Erik', 350, strftime('%Y-%m-%dT%H:%M:%S', 'now', 'localtime', '-5 hours')),
    (8, 'Anna', 40, strftime('%Y-%m-%dT%H:%M:%S', 'now', 'localtime', '-2 days'));
