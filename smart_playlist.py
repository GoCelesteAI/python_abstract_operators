# Smart Playlist System - Mini Project

from abc import ABC, abstractmethod

# Abstract media item
class MediaItem(ABC):
  def __init__(self, title, seconds):
    self.title = title
    self.seconds = seconds

  @abstractmethod
  def play(self):
    pass

  def duration_str(self):
    mins = self.seconds // 60
    secs = self.seconds % 60
    return f"{mins}:{secs:02d}"


# Song inherits MediaItem
class Song(MediaItem):
  def __init__(self, title, artist, seconds):
    super().__init__(title, seconds)
    self.artist = artist

  def play(self):
    return f"Playing song: {self.title} by {self.artist}"

  def __str__(self):
    return f"{self.title} - {self.artist} ({self.duration_str()})"


# Podcast inherits MediaItem
class Podcast(MediaItem):
  def __init__(self, title, host, seconds):
    super().__init__(title, seconds)
    self.host = host

  def play(self):
    return f"Playing podcast: {self.title} with {self.host}"

  def __str__(self):
    return f"{self.title} hosted by {self.host} ({self.duration_str()})"


# Playlist with operator overloading
class Playlist:
  def __init__(self, name):
    self.name = name
    self.items = []

  def add(self, item):
    self.items.append(item)
    return self

  def __add__(self, other):
    merged = Playlist(f"{self.name} + {other.name}")
    merged.items = self.items + other.items
    return merged

  def __len__(self):
    return len(self.items)

  def __contains__(self, title):
    return any(item.title == title for item in self.items)

  def __getitem__(self, index):
    return self.items[index]

  def __str__(self):
    header = f"Playlist: {self.name} ({len(self)} items, {self.total_duration})"
    lines = [f"  {i+1}. {item}" for i, item in enumerate(self.items)]
    return header + "\n" + "\n".join(lines)

  @property
  def total_duration(self):
    total = sum(item.seconds for item in self.items)
    mins = total // 60
    secs = total % 60
    return f"{mins}:{secs:02d}"


# Create playlists
print("=== Music Playlist ===")
music = Playlist("My Music")
music.add(Song("Bohemian Rhapsody", "Queen", 354))
music.add(Song("Imagine", "John Lennon", 183))
music.add(Song("Stairway to Heaven", "Led Zeppelin", 482))
print(music)

print()

print("=== Podcast Playlist ===")
podcasts = Playlist("My Podcasts")
podcasts.add(Podcast("Python Tips", "Guido", 1800))
podcasts.add(Podcast("Tech News", "Ada", 2400))
print(podcasts)

print()

# Merge playlists
print("=== Merged Playlist ===")
everything = music + podcasts
print(everything)

print()

# Search and index
print("=== Search and Index ===")
print(f"  'Imagine' in playlist: {'Imagine' in everything}")
print(f"  'Hello' in playlist: {'Hello' in everything}")
print(f"  First item: {everything[0]}")
print(f"  Last item: {everything[-1]}")

print()

# Play all items
print("=== Play All ===")
for item in everything.items:
  print(f"  {item.play()}")
