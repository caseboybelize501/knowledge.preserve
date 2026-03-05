# Knowledge.Preserve

Infrastructure for the knowledge that has never been written down —
living inside the last people who carry it — before it is gone.

## THE SPACE THAT DOESN'T EXIST

There is an extinction event happening in slow motion. Every week, people die
who are the last carriers of knowledge that was never written down: how to
read weather from cloud formations over a specific mountain range, how to
repair a particular loom using local materials, the complete pharmacopoeia of
a regional folk medicine tradition, the oral history of a family's migration
across three countries, the fishing knowledge of a coastal community whose
waters are now changed, the craft techniques of a workshop that closed when
its last master retired, the agricultural wisdom for a microclimate that no
university ever studied. None of this is in any database. None of it ever
will be unless someone records it now.

## SYSTEM OVERVIEW

### Capture Studio
Mobile-first recording environment where facilitators conduct LLaMA-guided
conversational interviews with knowledge holders, transcribing in real-time
with speaker-aware diarization, preserving original language alongside translation,
tagging knowledge domains, and flagging when the holder says something that
suggests deeper knowledge worth following.

### Living Archive
Community-controlled knowledge base where captured knowledge is stored not as
transcripts but as structured knowledge objects — each with the original audio,
a faithful transcript, an extracted knowledge graph of techniques and relationships,
the holder's own teaching suggestions, and access controls the community sets.

### Transmission Engine
Tools for apprentices and community members to learn from the archive — not
passive reading but guided learning sessions where LLaMA plays the role of the
knowledge holder, grounded strictly in their actual recorded words, walking
learners through techniques with the holder's own teaching style.

## ARCHITECTURE

Capture → Archive → Transmit with community access control

## STACK

- Frontend (capture) → React Native (mobile, offline-capable)
- Frontend (archive) → React (web, community portal)
- Backend            → FastAPI (Python)
- Transcription      → faster-whisper (local, multilingual, offline capable)
- Diarization        → pyannote.audio (speaker identification)
- Translation        → Helsinki-NLP OPUS-MT (local, 200+ language pairs)
- AI interviewer     → LLaMA.cpp via http://llama:8000/generate
- Knowledge graph    → Neo4j (technique nodes, relationship edges, context)
- Audio storage      → S3 (or local filesystem for offline-first communities)
- Database           → PostgreSQL (sessions, holders, access controls, lineage)
- Embeddings         → sentence-transformers (semantic knowledge search)
- Vector store       → ChromaDB (knowledge chunk retrieval for transmission)

## KEY PRINCIPLES

1. Dignity and agency of the knowledge holder (they control what is captured and how it is shared)
2. Linguistic fidelity (preserve idiom, metaphor, and voice — do not normalize into standard terminology)
3. Contextual richness (knowledge without context is just data — capture the when, where, why alongside the what)
4. Community ownership (the community decides access, not the platform)
5. Transmission design (captured knowledge must be structured for teaching, not just storage)

## LICENSE

MIT