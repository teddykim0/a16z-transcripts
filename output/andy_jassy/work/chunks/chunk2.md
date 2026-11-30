**Ben Horowitz**

Actually, on that: data centers, going back to when you started AWS, were probably the last thing in the world that you would believe would be a political issue. But here we are, particularly in the United States.

It's funny, and I'm sure you've experienced this, but nobody anywhere in the world is as anti-data-center as US politics, for whatever reason. Is there any merit to the anti-data-center argument?

Then how does that inform your strategy of what you built here, and what you build in the other regions?

**Andy Jassy**

Yeah. I'll give you some of the context that I have, or at least that I believe. If you think about everything we do in the world today: stock market, banking, healthcare, entertainment, shopping, education, business, ride hailing.

Everything we do is digitally driven. They're all using data centers in a very similar way.

**Ben Horowitz**

No, everybody is, "I'm anti-me. Right. I don't want to use my phone anymore."

**Andy Jassy**

They all use data centers, and that's before AI. AI is the biggest technology transformation of our time, which I think is saying something since we've lived through the internet and the cloud and mobile.

The reality is that for the type of infrastructure build-out we need to support the rapid growth we were just talking about on the AI side, there hasn't been anything like it in the world and in this country since maybe when we built out the highways and bridges in the 1950s.

That's the type of build-out we're going through. The country, and I think the world in general, but I say the US specifically, cannot afford not to build data centers. Or we will find that another country like China will establish all the leadership and all the norms there, and I don't think any of us are going to like that, either domestically or globally.

So we have to build data centers. Now, do I think there are ways that we can be doing it better, all of us as an industry, than we have? Of course. I think it's happening quickly, and everybody's learning together. But there are a number of what I would consider somewhere between myths and mistruths being propagated right now, because it's one of those issues where you have an easy villain.

Politically, and sometimes opportunists, like to find that villain to point at. I'll give you examples. The golf industry or the almond farming industry consume way more water than data centers do. Just as a data point, golf courses consume 200x more water than all our data centers. They consume more in two days than we do in a year in our data centers. That's a good example.

Or people talk about pollution. What happens is when you register new sites and you have backup generators, you have to register and show the amount if you ran all of those generators full time at full capacity. But of course, that never happens. You only run backup generators 0.1 of 1% of the year, like 10 hours a year for maintenance.

Or you talk about the energy rates. If you look in the different geographies in which we have a big data center presence, some of the energy rates have gone up, and some of the energy rates have gone down. But the real issue is that as a country, we have not invested in the infrastructure of our grids the way we've needed to, like there's going to be meaningful growth. Something was going to push it over to investment. It just turns out that AI, because it's growing so rapidly and so significantly, is the thing that pushed it over.

But building it out, of course, what you're going to find is that once you actually get that capacity, in most of the geographies, the rates will flatline or go down, as they have in Indiana or in Georgia or Mississippi. So there are things that we can do better.

The other thing people forget about is that in these geographies, the big data center providers are paying a lot of tax. If you look in St. Joseph County in Indiana, we've paid about $3 billion of tax. The communities get that money, and they get to spend it on things that really matter for those communities. So the communities get something out of it too.

We've built programs like Built Together. We just committed to another billion dollars in the communities in which we have data center presences over the next five years. We have to keep working on it with the communities. It has to be a public and private partnership.

But the build-out is so important to the future of the country. Imagine if we hadn't built out highways and bridges, and what the economic prosperity and the capabilities of the country would be. We have to keep it in perspective, and we have to be partners in the communities in which we build.

**Erik Torenberg**

Let's go back to the CapEx for a second. The $220 billion is $600 million a day, just to put it in perspective. I'm curious how you think about AI demand right now. Offline, we were talking about how you see it as a barbell. Maybe you can situate or contextualize the state of AI demand at the moment.

**Andy Jassy**

The first context piece is what I said earlier, which is that I can't believe how big and fast AI has grown. It's a few hundred times faster than the beginning of AWS in the first three years. That's a $25 billion run rate for us just in AI revenue in AWS in the first three years.

So it's really large, and yet it really is barbelled if you look at how demand is. On one end of the barbell are the AI labs, who are consuming gobs and gobs of compute unlike anything I've seen. Then there are a few runaway apps: ChatGPT, Claude Code, things like that.

On the other end of the barbell are enterprises who are largely using AI for cost avoidance and productivity, so automating customer service or fraud or business process automation. In the middle of the barbell are the current production workloads of enterprises. Many of them are using AWS and using inference today, but I would say the overwhelming majority still aren't in any pervasive way.

That, I think, is going to be the largest absolute segment of AI usage, and you're going to see that. It's hard for me to predict the rate at which that'll happen. It's happening to a greater extent every year. I don't think it's going to wait for 5-7 years. It never happens in one fell swoop. But if you just zoom out 5-7 years and look at what it'll be like, I think quite a few, if not most, of the enterprise applications that we use and that exist today are going to be using inference in a pervasive way.

There is just a lot of growth in front of us.

**Ben Horowitz**

There's this impending data center, chip, memory, everything shortage that's upon us in really 2027. Everybody's building now, but it's not going to be ready necessarily by the end of the year, and demand's not slowing down at all.

How do you think about it when faced with the big labs being willing to pay maybe anything, or almost anything, for power, cooling, chips, the environment? Then you've got these old, been-around-a-long-time customers who are paying their regular rates to run their businesses.

Is there any business pressure to go, "Well, maybe we should buy out the old guys and sell them to the new guys, because they'll pay us whatever"? And the old guys, I can't double their prices. That wouldn't be fair. How do you think about that? Because it's such a weird thing. You've got people you've had in there for 20 years doing a thing that's, as you say, probably going to inference, and then you've got these new guys who are insatiable. They'll buy anything.

**Andy Jassy**

Yeah. It's a good question. We don't think of it quite the way you're talking about, but I can completely understand. If you think about it, there's only so much data center and power today. There's only so much memory, and I don't think that shortage ends in 2027.

Coming back to the capital investment, one of the reasons I believe we could invest a lot more and it wouldn't be a bad use of capital is that '26 is obviously sold out at this point. '27 is largely sold out. We always leave a certain amount for on-demand in our inference service Bedrock or EC2, but all the big chunks are largely sold out.

A good chunk of '28 is sold out. There's so much demand. If you think about the AI business and what we call the core business, think of core as non-AI. They're both growing at really rapid rates right now. If you have only a certain amount of memory, you have to decide how much of the memory you want to allocate to HBM, to the AI accelerators, versus to DRAM in your core.

So these are real trade-offs you have to make, but I would say that where we start on this issue is being customer focused. We have deep relationships and partnerships with our customers in AWS. During the pandemic, unlike our competitors, who I think tried to figure out how to optimize within quarters to drive revenue as much as possible in a world where companies were going to cost optimize, we took a different approach.

We proactively had our field go out and help customers figure out how they can cost optimize, even though we knew it would diminish our revenue short and medium term. We're going to help our customers be successful, because our very strong belief is that if we help customers over a long period of time, our business will come along with it.

It's the same thing here on the core. You could do calculations and decide that you have customers who, because of the scarcity and their willingness to pay, would pay more, to squeeze out your core customers. But they're running their businesses on top of AWS. They're running all their core applications.

We're not going to squeeze our customers, and we're going to make sure that they can scale. Then our job is to try to figure out how to have as much capacity as we can. That's to allow not just our core customers, but all of our customers who want to use us on the AI side, and people want to use us on the AI side, to be able to do so. And to do so in a way where it's sustainably economical for us as well.

I wish I could tell you that I thought the supply constraints would be just a 2027 issue. I think we'll see them in different components for several years. I think that we're probably putting more capacity in than anybody else, because we are very passionate about continuing to be the significant leader in the infrastructure and AI space, like we've been.

But as I said, we're spending $220 billion or so this year. We could spend a lot more, and it wouldn't be a bad use of capital, both medium to long-term. And I think we still probably wouldn't satisfy all the demand. There is just an incredible demand right now.

**Ben Horowitz**

Amazing.

Speaking of that, you did something back in 2015 when you bought Annapurna Labs. You probably weren't really thinking, maybe you were, about giant AI demand in 2015, because there just wasn't much AI demand in 2015. So what drove that decision, and how has it paid off in this new world?
