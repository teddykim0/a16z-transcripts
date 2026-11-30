**Andy Jassy**

Yeah. I think the Annapurna team is one of the most talented teams and set of people I've ever had a chance to work with. It's one of the very best acquisitions we've done at Amazon in the history of the company, if not the best. We foresaw some pieces, but we did not make the Annapurna purchase for AI chips, per se.

When you get to a certain scale, you start to have access and visibility to patterns of customers at very large scale. You realize that if you can vertically integrate and build certain capabilities yourself, you'd be able to provide more value for customers and better economics for the business itself.

What Annapurna started as for us was just on the core EC2 server. We felt like we were using too much of the server for virtualization and for networking and for security and for storage. We wanted to be able to use nearly 100% of the server for compute for customers. We had been working with Annapurna before we acquired them on this NIC that offloaded those components to the NIC, to allow us to have as much of the server for compute as possible.

We really liked the team, and we really liked the product that we collaborated with them on together. We realized that was going to end up being in virtually every EC2 server, and it's turned out to be in every server we have. So we originally bought it because that was going to be a core capability of our compute capabilities. Because the team was so talented at building chips, we felt like they could probably build other chips too.

At that time, we had this very deep partnership with Intel, and we still have a deep partnership with them. But Intel had virtually all of the CPU share. When you have a partner who has virtually all the share, they're not often thinking about how to drive price performance.

They're trying to think about other features that allow them to get more share and drive more revenue. By the way, it's totally understandable. These are some of the dynamics of how markets work. It's part of how the innovator's dilemma comes up. We had tried to push on price performance, and it was hard for us to get attention there.

But we had customers who wanted to move more and more of their on-premises workloads to the cloud, and they wanted better price performance. So the next thing we turned that Annapurna team loose on was to build a CPU chip. They built Graviton, which 99% of our top thousand EC2 customers use very pervasively today.

It's about 40% more price performant than other x86 processors. That has been hugely impactful for our customers and for our business. A few years ago, we saw that same movie in the AI space, where you really had one dominant provider who's very good. We had a deep partnership with them, we still have a deep partnership with them, and we will for as long as I can foresee.

But they have giant markets and lots of different products they're building, and priorities. We knew our customers needed better price performance. That's why we spun out a separate team in Annapurna to build an AI accelerator, which we call Trainium. It's also about 30-40% more price performant than the other comparable processors.

When you talk about that middle of the barbell we were just talking about, you can ask, "What are the things that will change that middle of the barbell to have more of those current enterprise production apps using inference?" There are a couple things. Some of it is the talent that's comfortable doing post-training and fine-tuning, and some of it is the talent and organizational muscle that knows how to prioritize what to go after and how to do it.

But a big, big chunk of it is the cost of inference. The cost of inference has come down quite a bit in the last few years, but it's still an order of magnitude too expensive, in my opinion, for it to be used as pervasively as possible. If you're asking enterprises to rewrite their applications that use CPU today with AI accelerators, and the difference in those costs is very significant, the amount of incremental benefit they have to get from having the AI accelerators on there is a much higher bar to want to rewrite those apps.

If you can take the cost of inference down, that bar is much lower. All applications are going to be better and smarter, more capable with AI accelerators and inference. So a really important part of customers being able to use AI pervasively is driving the cost of inference down, and our chips business is a big piece of that.

**Ben Horowitz**

Yeah. I can tell you from our own firm that it can get very expensive. We had one employee spend $2 million in the last… Doing good work, but I was like, "Okay, this inference is not that cheap."

One of the things that you've done is you've made some investments, particularly in Anthropic and OpenAI, very large investments.

I think $18 billion in Anthropic and like $50 billion in OpenAI, or something like that. What got you to want to do that? That and similar investments from NVIDIA and so forth got Wall Street up in a tizzy, because it reminded them of the bad old days of the dot-com boom and so forth.

How did you think about that, particularly since they are also customers? Why did that make sense for you to do?

**Andy Jassy**

Both of those companies are really impressive teams and really impressive companies. The rate at which they've grown their businesses, at least in the top line, I don't know if we've ever seen anything like it.

It's really unbelievable. So to us, it's a combination of who these teams are, the technology and the models that they've built and some of the applications they've built, our belief in how transformative AI is, and the fact that we believe these are going to be two of the most successful companies in this space over a long period of time. Not everyone's going to be a winner, but there are going to be a lot of very successful companies in this space.

We believe these will be two of them. Then there's the fact that we partner so closely. If I start with Anthropic, where we've had the longer partnership, we have so many customers that run Anthropic in Bedrock, in our inference service. I think customers are most successful running Anthropic in Bedrock.

We have had a deep partnership with them on chips, where they have been building on top of Trainium for a while. I think it's been very good for Anthropic. I think it's been very good for our Trainium team. We've both learned quite a bit from each other. So we have a deep partnership with them. With both our belief in the future of AI, the belief of those companies and the partnership, it made sense for us to make investments as part of those partnerships.

Then on the OpenAI side, we just had so many customers who wanted to use OpenAI and AWS, and they weren't able to do so because of their prior business arrangements that they had. For a long time, I think the companies had a lot of mutual respect and desire to work together.

So this is another one of those where, over a series of conversations and months, we got the ability to run OpenAI in Bedrock. We built a unique product together in the stateful runtime environment, which is how I think all agents are going to be built moving forward. You're going to need state.

Like Anthropic, they made a multi-year, multi-gigawatt commitment to Trainium. We just believe that that is going to be one of the most successful companies in the space over a long period of time. All those made it make sense for us to have deeper partnerships and investments.

**Ben Horowitz**

Switching over to kind of how you use AI to build a company.

You said the Bedrock team rebuilt your inference engine with six engineers in 76 days, and that would've taken 40 people a year. That's pretty different. Amazon is kind of famous for the two-pizza teams. What is your current organizational design thinking, given the technology?

It does seem to really change things. We got super, super specialized over the years, with designers and product managers and front-end engineers and backend engineers and this and that and the other. Now all of a sudden, everybody's a Renaissance person.

How do you think about that in terms of org design?

**Andy Jassy**

Yeah, I agree with what you're saying. I think the Bedrock experience that you alluded to was very eye-opening for everybody here. We spent a bunch of time sharing that story internally to inspire people and remind people what's possible.

Because over time, what ends up happening — I started at the company 29 years ago. I started as an assistant product manager, and I was the product manager for, I don't know, five products. Today, when companies get successful and they get bigger and the products get bigger, you end up where a product manager works on one product, and they just own one slice of it, like they own pricing. Everybody becomes more specialized. Everybody accepts that that's the way you have to do business if you're building something big and successful, and it's not.

It's definitely not when you look at what's happening with AI. If I look at the last week, we're working on some things around agents in our consumer business. We've a whole bunch of investments there, but we had an idea that we really liked, and we agreed on Thursday we were going to try and have a real working prototype for that.

We had four or five people who, over the weekend, had it operating in an 80% shippable way by Sunday. Those are different worlds that you live in. So what it means for the future of organizations is, number one, I think we're going to have fewer humans doing the work that they're doing today, in the future, than we have today.

Just look at the amount of coding that's being done agentically. Look at the amount of customer service and business intelligence and research. Fast-forward to just thinking how spreadsheets are going to be built, or the number of lawyers.

You're not going to have no people, but in the future you're not going to have as many humans as we've all thrown at scale as businesses have gotten bigger. There are going to be different jobs and new jobs, some of which we know about and some of which we don't know about, that will arise as AI and robotics and space develop.

There are going to be all sorts of new jobs, but we're going to have fewer humans doing what they've done today. I think the teams will be much smaller than they are right now. You're going to have smaller teams that have people who can work cross-functionally.

They don't only own one sliver, because the models are going to be able to get them 80% of the way there on a lot of these different functions. I think that every team will start at a much more advanced stage than we have in the past. So you're going to be able to invent much more expansively and much more quickly.

I do think there's a bunch of things that have to change. The startups starting today, most of them are starting agent native, or AI native, right from the start. All the larger companies who've been in business for a while are going to have to figure out how to actually build at that same pace. I think that some of them will figure it out.

When you have a big business with a lot of capabilities and a loyal customer base, some of them will move very slowly to figure it out, and they will be more vulnerable, in my opinion, to startups. I predict that companies will have to rewrite almost all of their code to be agentically capable. They're going to have to allow agents to be updating different pieces of code.

You're going to have to build constraints there. If you just look at security, it's kind of interesting. If you look at all of the nervousness of the last month or two about models, they are focused on the more fantastical scenarios. By the way, they're possible.

Is it possible an evil botnet will take over everything? It's possible, and it's possible you can infuse robots with malicious intent. They're all possible. I personally think we're going to figure that out together, as an industry and private public segment. But—

**Ben Horowitz**

I think you got to start by paying attention to some of the things

**Andy Jassy**

Yeah. But the thing that's interesting is that I don't think that there is enough discussion about the more immediate-term risks, which are really around cybersecurity.

These models find so many more vulnerabilities than you did before, that humans weren't finding. Maybe you could argue if they could or couldn't, but they just weren't finding them.

So if you fast-forward, I think that the way that applications are going to have to be able to respond to imminent security threats is going to be in minutes. Today, if you think about it, you find vulnerabilities, people classify the vulnerabilities, people develop patches.

Then even if you do that part quick, most companies take a long time to deploy because there are all these dependencies. You're going to have to deploy in minutes. If you don't actually have your applications rewritten to be able to be updated by agents, you're going to have no chance in that new world.

So I just think all organizations are going to be reinvented. I think the companies that prioritize are going to be in much better shape than those that don't.

**Ben Horowitz**

Yeah. It seems like we as an industry did not do a great job of architecting everything, from the big systems to embedded devices, with good security architecture.

The day of reckoning is here. I think the good news is that's a big opportunity for new companies, new efforts, people to do things. But from what we're saying, it is the threat. The theoretical, thought-experiment threats, maybe they'll happen, maybe they won't, but this is clear and present.

**Andy Jassy**

Yeah. Almost every partner and customer we talk to on the AWS side, every company of any size, is worried about the security piece. We've got a professional services practice where we're helping a lot of our customers. We've built a service called Continuum that identifies a lot of these vulnerabilities and builds patches.

But it's easier to say than to do. For a lot of companies and a lot of engineers, it isn't exciting sometimes to focus on the security piece. It's easy to wait until there are problems, and if you protect data that matters, it's a bad idea.
