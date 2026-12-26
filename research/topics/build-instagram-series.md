
Reel 1

Let's build Instagram with AI

Build a basic app where users can upload photos, like posts, and comment. Use Claude to build the MVP.

Concept: AI-assisted development

Reel 2

What if multiple people want to use it?

Add authentication, user profiles, and ownership of posts.

Concept: Authentication and authorization

Reel 3

Why does everything disappear when I refresh?

Add PostgreSQL to persist users, posts, likes, and comments.

Concept: Databases and data modeling

Reel 4

Where do we store millions of photos?

Move image files to object storage and keep image URLs in the database.

Concept: Object storage

Reel 5

Why is our app getting slower?

Introduce caching for frequently accessed data, such as popular posts.

Concept: Redis and caching

Reel 6

Why does it take so long to load photos?

Serve images through a CDN instead of fetching every image from the origin.

Concept: Content delivery networks

Reel 7

How does Instagram show you posts from people you follow?

Build a following feed. Introduce feed generation and the trade-offs between fan-out on write and fan-out on read.

Concept: Feed architecture

Reel 8

What happens when millions of people upload photos?

Introduce background workers and a message queue for image processing and notifications.

Concept: Asynchronous processing

Reel 9

What if a million people use our app simultaneously?

Introduce load balancing, multiple backend instances, and horizontal scaling.

Concept: Scalability and bottlenecks

Finale · Reel 10

Congratulations. You just designed Instagram.

Bring together the components into one simplified system architecture. Explain how the pieces interact and show the finished app.

Concept: System design
