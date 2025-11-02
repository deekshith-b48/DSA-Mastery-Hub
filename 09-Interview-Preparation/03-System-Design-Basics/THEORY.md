# System Design Basics - Interview Preparation

## Overview
Fundamental concepts and strategies for system design interviews. Learn to design scalable, reliable, and efficient systems from scratch.

## 🎯 What is System Design?

### Definition
System design is the process of defining the architecture, components, modules, interfaces, and data for a system to satisfy specified requirements.

### Interview Focus
- Design large-scale distributed systems
- Handle millions/billions of users
- Ensure scalability, reliability, performance
- Make trade-offs and justify decisions

## 📋 System Design Interview Process

### Structure (45-60 minutes)

1. **Requirements Clarification (5-10 min)**
   - Functional requirements
   - Non-functional requirements
   - Scale estimation
   - Ask clarifying questions

2. **High-Level Design (10-15 min)**
   - Main components
   - API design
   - Database schema
   - Basic architecture

3. **Detailed Design (20-25 min)**
   - Component interactions
   - Data flow
   - Algorithms
   - Specific technologies

4. **Scaling & Optimization (10-15 min)**
   - Identify bottlenecks
   - Scaling strategies
   - Optimization techniques
   - Trade-offs

## 🔍 Requirements Gathering

### Functional Requirements
- **What** the system should do
- Core features
- User actions
- System behaviors

**Questions to Ask:**
- What are the main features?
- Who are the users?
- What operations need to be supported?
- Any constraints on operations?

### Non-Functional Requirements
- **How well** the system should perform
- Performance (latency, throughput)
- Scalability (users, data)
- Reliability (availability, fault tolerance)
- Consistency
- Security

**Questions to Ask:**
- Expected number of users?
- Expected traffic?
- Acceptable latency?
- Availability requirements?
- Consistency requirements?

### Scale Estimation
- **Users**: DAU (Daily Active Users), MAU
- **Traffic**: QPS (Queries Per Second), RPS
- **Storage**: Data size, growth rate
- **Bandwidth**: Network requirements

**Example Calculations:**
```
DAU: 100 million
Read:Write ratio: 100:1
Peak traffic: 2x average
Storage per user: 100 KB
Growth: 10% monthly
```

## 🏗️ System Design Components

### 1. Load Balancer

**Purpose:** Distribute traffic across multiple servers

**Types:**
- **Round Robin**: Equal distribution
- **Least Connections**: Send to server with fewest connections
- **IP Hash**: Route based on client IP
- **Weighted**: Assign weights to servers

**Benefits:**
- High availability
- Better performance
- Scalability

### 2. API Gateway

**Purpose:** Single entry point for all client requests

**Functions:**
- Request routing
- Authentication/Authorization
- Rate limiting
- Request/Response transformation
- Logging and monitoring

### 3. Application Servers

**Purpose:** Handle business logic

**Considerations:**
- Stateless design (for horizontal scaling)
- Session management (if needed)
- Caching strategies
- Connection pooling

### 4. Database

**Types:**
- **SQL**: ACID properties, structured data (MySQL, PostgreSQL)
- **NoSQL**: 
  - **Key-Value**: Fast lookups (Redis, DynamoDB)
  - **Document**: Flexible schema (MongoDB)
  - **Column**: Wide columns (Cassandra)
  - **Graph**: Relationships (Neo4j)

**Database Scaling:**
- **Read Replicas**: Scale reads
- **Sharding**: Partition data
- **Caching**: Reduce database load

### 5. Caching

**Purpose:** Store frequently accessed data in fast memory

**Strategies:**
- **Cache-Aside**: Application manages cache
- **Write-Through**: Write to cache and DB
- **Write-Back**: Write to cache, async to DB
- **Refresh-Ahead**: Proactively refresh

**Technologies:**
- **Redis**: In-memory data store
- **Memcached**: Distributed memory caching
- **CDN**: Content delivery network

### 6. Message Queue

**Purpose:** Asynchronous communication between services

**Use Cases:**
- Decouple services
- Handle bursts
- Background processing
- Event-driven architecture

**Technologies:**
- **RabbitMQ**: Message broker
- **Apache Kafka**: Distributed streaming
- **Amazon SQS**: Managed queue service

### 7. CDN (Content Delivery Network)

**Purpose:** Distribute content geographically

**Benefits:**
- Reduce latency
- Reduce server load
- Better user experience

**Use Cases:**
- Static content (images, videos)
- Static web pages
- API responses (if cacheable)

## 🎨 Common System Design Patterns

### 1. Microservices Architecture

**Characteristics:**
- Small, independent services
- Each service has own database
- Communication via APIs
- Independent deployment

**Pros:**
- Scalability
- Technology diversity
- Fault isolation

**Cons:**
- Complexity
- Network latency
- Data consistency

### 2. Monolithic Architecture

**Characteristics:**
- Single application
- Shared database
- Tightly coupled

**Pros:**
- Simpler
- Easier development
- Better performance (no network calls)

**Cons:**
- Harder to scale
- Technology lock-in
- Single point of failure

### 3. Event-Driven Architecture

**Characteristics:**
- Services communicate via events
- Asynchronous
- Loose coupling

**Use Cases:**
- Real-time systems
- High throughput
- Multiple consumers

### 4. CQRS (Command Query Responsibility Segregation)

**Characteristics:**
- Separate read and write models
- Optimize for different operations
- Event sourcing often combined

**Use Cases:**
- High read/write ratio
- Different read/write patterns

## 📊 System Design Examples

### 1. URL Shortener (like bit.ly)

**Requirements:**
- Shorten long URLs
- Redirect to original URL
- High availability
- Handle millions of URLs

**Components:**
- **API Server**: Handle requests
- **Database**: Store URL mappings
- **Cache**: Store popular URLs
- **Load Balancer**: Distribute traffic

**Scale Estimation:**
- 100M URLs/month
- 100:1 read:write ratio
- 1000 QPS writes, 100K QPS reads

**Design:**
- Base62 encoding for short URLs
- Database sharding by hash
- Cache popular URLs
- CDN for static assets

### 2. Chat System (like WhatsApp)

**Requirements:**
- Real-time messaging
- One-on-one and group chats
- Message delivery
- Handle millions of users

**Components:**
- **Chat Service**: Handle messages
- **Presence Service**: Online/offline status
- **Message Queue**: Handle message delivery
- **Database**: Store messages
- **WebSocket**: Real-time connection

**Design:**
- WebSocket for real-time
- Message queue for delivery
- Database for persistence
- Caching for active users

### 3. Twitter/News Feed

**Requirements:**
- Post tweets
- Follow users
- Timeline generation
- Real-time updates

**Components:**
- **Write Service**: Handle tweets
- **Feed Service**: Generate timelines
- **Graph Service**: Manage followers
- **Cache**: Store timelines

**Design Approaches:**
- **Pull Model**: Fetch on demand
- **Push Model**: Pre-compute timelines
- **Hybrid**: Push for active users, pull for others

### 4. Distributed Cache

**Requirements:**
- High availability
- Low latency
- Handle cache misses
- Eviction policies

**Design:**
- Consistent hashing for distribution
- Replication for availability
- Cache-aside pattern
- LRU eviction

## 🔧 Design Considerations

### Scalability

**Horizontal Scaling:**
- Add more servers
- Stateless application servers
- Load balancing

**Vertical Scaling:**
- Increase server resources
- Limited scalability
- Single point of failure

### Reliability

**High Availability:**
- Redundancy
- Failover mechanisms
- Health checks

**Fault Tolerance:**
- Graceful degradation
- Circuit breakers
- Retry mechanisms

### Performance

**Latency Optimization:**
- Caching
- CDN
- Database optimization
- Connection pooling

**Throughput Optimization:**
- Load balancing
- Async processing
- Batching

### Consistency

**Consistency Models:**
- **Strong Consistency**: All nodes see same data
- **Eventual Consistency**: Data becomes consistent over time
- **Weak Consistency**: May see stale data

**CAP Theorem:**
- **Consistency**: All nodes see same data
- **Availability**: System remains operational
- **Partition Tolerance**: Works despite network partitions
- **Can only guarantee 2 of 3**

## 📐 Design Process Template

### Step 1: Requirements
- [ ] Functional requirements
- [ ] Non-functional requirements
- [ ] Scale estimation

### Step 2: High-Level Design
- [ ] Main components
- [ ] API design
- [ ] Database schema
- [ ] Basic architecture diagram

### Step 3: Detailed Design
- [ ] Component interactions
- [ ] Data flow
- [ ] Algorithms
- [ ] Specific technologies

### Step 4: Scaling
- [ ] Identify bottlenecks
- [ ] Scaling strategies
- [ ] Optimization techniques
- [ ] Trade-offs discussion

## 💡 Interview Tips

### Communication
- Think out loud
- Ask clarifying questions
- Draw diagrams
- Explain trade-offs
- Justify decisions

### Common Mistakes to Avoid
- Jumping to solutions too quickly
- Not asking clarifying questions
- Ignoring scale estimation
- Not discussing trade-offs
- Focusing only on code

### What Interviewers Look For
- Problem-solving approach
- Ability to handle ambiguity
- System thinking
- Knowledge of distributed systems
- Communication skills
- Trade-off analysis

## 📚 Learning Resources

### Books
- "Designing Data-Intensive Applications" by Martin Kleppmann
- "System Design Interview" by Alex Xu
- "High Scalability" blog

### Websites
- System Design Primer (GitHub)
- High Scalability blog
- AWS Architecture Center

### Practice
- System design mock interviews
- Design real systems
- Study existing systems
- Read engineering blogs

## 🔗 Related Resources

- [Company-Wise Preparation](./../01-Company-Wise-Preparation/THEORY.md)
- [Mock Interviews](./../05-Mock-Interviews/THEORY.md)
- [Whiteboard Sessions](./../04-Whiteboard-Sessions/THEORY.md)

---

**Master system design through practice, study, and understanding trade-offs!**
