import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import scipy.stats
plt.rcParams["figure.figsize"]=(7,7)
v1=scipy.stats.norm.rvs(loc=0,scale=1,size=10)
print('Mean',v1.mean())
print('std dev',v1.std())
sns.distplot(v1)
plt.show()
v2=scipy.stats.norm.rvs(loc=0,scale=1,size=100)
print('Mean',v2.mean())
print('std dev',v2.std())
sns.distplot(v2)
plt.show()
print(scipy.stats.norm.pdf(-1))
print(scipy.stats.norm.pdf(np.arange(-3,-1,0.01),loc=0,scale=1))
print(scipy.stats.norm.cdf(x=-1,loc=0,scale =1))
print(1-scipy.stats.norm.cdf(x=-1,loc=0,scale =1))
#left tail
plt.fill_between(x=np.arange(-3,3,0.01), 
                 y1=scipy.stats.norm.pdf(np.arange(-3,3,0.01)),
                 facecolor='blue',
                 alpha=0.5)
plt.vlines(x=-1,ymin=0,ymax=0.24,linestyles='dashed')
plt.show()
plt.fill_between(x=np.arange(-3,-1,0.01),
                 y1=scipy.stats.norm.pdf(np.arange(-3,-1,0.01)),
                 facecolor='blue',edgecolor='black',
                 alpha=0.5)
plt.fill_between(x=np.arange(-1,3,0.01),
                 y1=scipy.stats.norm.pdf(np.arange(-1,3,0.01)),
                 facecolor='red',edgecolor='black',
                 alpha=0.5)
prob_under_neg1 = scipy.stats.norm.cdf(x=-1, loc=0, scale=1)
plt.text(x=-2,y=0.03,s=round(prob_under_neg1,3))
plt.vlines(x=-1, ymin=0, ymax=0.24, linestyles='dashed')
plt.show()
plt.fill_between(x=np.arange(-3,-1,0.01),
                 y1=scipy.stats.norm.pdf(np.arange(-3,-1,0.01)),
                 facecolor='blue',edgecolor='black',
                 alpha=0.5)
plt.fill_between(x=np.arange(-1,1,0.01),
                 y1=scipy.stats.norm.pdf(np.arange(-1,1,0.01)),
                 facecolor='red',edgecolor='black',
                 alpha=0.5)
plt.fill_between(x=np.arange(1,3,0.01),
                 y1=scipy.stats.norm.pdf(np.arange(1,3,0.01)),
                 facecolor='blue',edgecolor='black',
                 alpha=0.5)
plt.vlines(x=-1, ymin=0, ymax=0.24, linestyles='dashed')
plt.vlines(x=1, ymin=0, ymax=0.24, linestyles='dashed')
plt.show()
plt.rcParams["figure.figsize"]=(5,5)
plt.fill_between(x=np.arange(-3,-1,0.01),
                 y1=scipy.stats.norm.pdf(np.arange(-3,-1,0.01)),
                 facecolor='blue',edgecolor='black',
                 alpha=0.5)
plt.fill_between(x=np.arange(-1,1,0.01),
                 y1=scipy.stats.norm.pdf(np.arange(-1,1,0.01)),
                 facecolor='red',edgecolor='black',
                 alpha=0.5)
plt.fill_between(x=np.arange(1,3,0.01),
                 y1=scipy.stats.norm.pdf(np.arange(1,3,0.01)),
                 facecolor='blue',edgecolor='black',
                 alpha=0.5)
plt.vlines(x=-1, ymin=0, ymax=0.24, linestyles='dashed')
plt.vlines(x=1, ymin=0, ymax=0.24, linestyles='dashed')
plt.show()
plt.fill_between(x=np.arange(-3,3,0.01),
                 y1= scipy.stats.norm.pdf(np.arange(-3,3,0.01)) ,
                 facecolor='blue',
                 alpha=0.5)

plt.vlines(x=-1,ymin=0,ymax=0.24,linestyles='dashed')
plt.show()
print(scipy.stats.binom.rvs(n=10,p=0.5))
print(scipy.stats.binom.rvs(size=5,n=10,p=0.5,random_state=0))
print(scipy.stats.binom.rvs(size=15,n=10,p=0.5,random_state=0))
ax=sns.distplot(scipy.stats.binom.rvs(size=15,n=10,p=0.5,random_state=0),kde=False,hist_kws={"color": 'b', 'alpha': 0.8})
x=sns.distplot(scipy.stats.binom.rvs(size=40,n=10,p=0.5,random_state=0),kde=True,hist_kws={"color": 'b', 'alpha': 0.8})
scipy.stats.binom.pmf(n=20,p=0.9,k=9)#probability mass function
#for 0 to 9
k_range=np.arange(0,10)
scipy.stats.binom.pmf(n=20,p=0.5,k=k_range)
print(sum(scipy.stats.binom.pmf(n=20,p=0.5,k=k_range)))

  



















