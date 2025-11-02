# Setup Guide

## Python Environment Setup

### 1. Create Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Verify Installation
```bash
python -c "import numpy, matplotlib; print('Setup successful!')"
```

## Java Environment Setup

### 1. Prerequisites
- Java JDK 17 or higher
- Gradle 7.0 or higher

### 2. Build Project
```bash
./gradlew build
```

### 3. Run Tests
```bash
./gradlew test
```

### 4. Run Benchmarks (if implemented)
```bash
./gradlew jmh
```

## IDE Setup

### VS Code
- Install Python extension
- Install Java Extension Pack
- Install Markdown Preview Enhanced

### IntelliJ IDEA
- Import as Gradle project
- Enable annotation processing for JMH
- Configure Python SDK

## Project Structure Navigation

1. **Foundations** - Start here for basics
2. **Data Structures** - Core data structures
3. **Algorithms** - Algorithm implementations
4. **Problem Patterns** - Common problem types
5. **Competitive Programming** - Contest preparation
6. **Interview Preparation** - Interview resources

## Learning Path

1. Complete Foundations modules
2. Study Data Structures systematically
3. Master Algorithms
4. Practice Problem Patterns
5. Prepare for Interviews

---

Happy Learning! 🚀

