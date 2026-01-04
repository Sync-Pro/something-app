from fastapi import FastAPI, Depends, HTTPException, Request
from fastapi.responses import RedirectResponse
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy import Column, Integer, String, Text, TIMESTAMP, ForeignKey, BigInteger
from sqlalchemy.sql import func
import databases
import os
from datetime import datetime
from user_agents import parse
import geoip2.database
import uuid

app = FastAPI()

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+asyncpg://user:password@localhost/analytics")
engine = create_async_engine(DATABASE_URL)
SessionLocal = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)
Base = declarative_base()

class Campaign(Base):
    __tablename__ = "campaigns"
    id = Column(Integer, primary_key=True)
    name = Column(String(255), nullable=False)
    created_at = Column(TIMESTAMP, default=func.now())
    updated_at = Column(TIMESTAMP, default=func.now())

class Link(Base):
    __tablename__ = "links"
    id = Column(Integer, primary_key=True)
    slug = Column(String(50), unique=True, nullable=False)
    destination_url = Column(Text, nullable=False)
    campaign_id = Column(Integer, ForeignKey("campaigns.id"))
    utm_source = Column(String(255))
    utm_medium = Column(String(255))
    utm_campaign = Column(String(255))
    utm_content = Column(String(255))
    created_at = Column(TIMESTAMP, default=func.now())
    clicks_count = Column(BigInteger, default=0)

class Click(Base):
    __tablename__ = "clicks"
    id = Column(Integer, primary_key=True)
    link_id = Column(Integer, ForeignKey("links.id"))
    timestamp = Column(TIMESTAMP, default=func.now())
    referrer = Column(Text)
    user_agent = Column(Text)
    ip_address = Column(String(45))
    country = Column(String(2))
    device_type = Column(String(50))
    browser = Column(String(50))
    os = Column(String(50))
    utm_source = Column(String(255))
    utm_medium = Column(String(255))
    utm_campaign = Column(String(255))
    utm_content = Column(String(255))

async def get_db():
    async with SessionLocal() as session:
        yield session

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

@app.get("/r/{slug}")
async def redirect(slug: str, request: Request, db: AsyncSession = Depends(get_db)):
    from sqlalchemy import select, update
    
    result = await db.execute(select(Link).where(Link.slug == slug))
    link = result.scalar_one_or_none()
    
    if not link:
        raise HTTPException(status_code=404)
    
    user_agent_str = request.headers.get("user-agent", "")
    user_agent = parse(user_agent_str)
    ip_address = request.client.host
    
    click = Click(
        link_id=link.id,
        referrer=request.headers.get("referer"),
        user_agent=user_agent_str,
        ip_address=ip_address,
        device_type=user_agent.device.family,
        browser=user_agent.browser.family,
        os=user_agent.os.family,
        utm_source=link.utm_source,
        utm_medium=link.utm_medium,
        utm_campaign=link.utm_campaign,
        utm_content=link.utm_content
    )
    
    db.add(click)
    await db.execute(update(Link).where(Link.id == link.id).values(clicks_count=Link.clicks_count + 1))
    await db.commit()
    
    return RedirectResponse(url=link.destination_url, status_code=302)

@app.post("/api/links")
async def create_link(data: dict, db: AsyncSession = Depends(get_db)):
    from sqlalchemy import select
    
    slug = data.get("slug") or str(uuid.uuid4())[:8]
    
    existing = await db.execute(select(Link).where(Link.slug == slug))
    if existing.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="Slug already exists")
    
    link = Link(
        slug=slug,
        destination_url=data["destination_url"],
        campaign_id=data.get("campaign_id"),
        utm_source=data.get("utm_source"),
        utm_medium=data.get("utm_medium"),
        utm_campaign=data.get("utm_campaign"),
        utm_content=data.get("utm_content")
    )
    
    db.add(link)
    await db.commit()
    await db.refresh(link)
    return {"id": link.id, "slug": link.slug, "url": f"/r/{link.slug}"}

@app.get("/api/analytics")
async def get_analytics(db: AsyncSession = Depends(get_db)):
    from sqlalchemy import select, func
    
    total_clicks = await db.scalar(select(func.count(Click.id)))
    clicks_by_source = await db.execute(
        select(Click.utm_source, func.count(Click.id))
        .group_by(Click.utm_source)
    )
    clicks_by_campaign = await db.execute(
        select(Click.utm_campaign, func.count(Click.id))
        .group_by(Click.utm_campaign)
    )
    
    return {
        "total_clicks": total_clicks or 0,
        "by_source": [{"source": s, "count": c} for s, c in clicks_by_source],
        "by_campaign": [{"campaign": c, "count": cnt} for c, cnt in clicks_by_campaign]
    }

@app.post("/api/campaigns")
async def create_campaign(data: dict, db: AsyncSession = Depends(get_db)):
    campaign = Campaign(name=data["name"])
    db.add(campaign)
    await db.commit()
    await db.refresh(campaign)
    return {"id": campaign.id, "name": campaign.name}

@app.get("/api/campaigns")
async def list_campaigns(db: AsyncSession = Depends(get_db)):
    from sqlalchemy import select
    
    result = await db.execute(select(Campaign))
    campaigns = result.scalars().all()
    return [{"id": c.id, "name": c.name} for c in campaigns]

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)