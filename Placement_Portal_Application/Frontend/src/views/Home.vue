<template>
  
  <div class="body">
    <div class="container">
        <span class="welcome-badge">2026 Recruitment Cycle</span>
        <h1>Career Hub <br>Placement Portal</h1>
        <p>
            Connect with top-tier recruiters and manage your applications in one centralized data-driven environment.
        </p>
        
        <div class="action-area">
           
              <router-link class="btn btn-login" to="login">Login</router-link>
          
            
              <router-link class="btn btn-register" to="register">Register</router-link>
            
        </div>

        <div class="footer-note">
            Powered by University Career Services
        </div>
    </div>
  
  </div>
</template>


<style>
       
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Plus Jakarta Sans', sans-serif;
        }

        body {
            background-color:  #f8fafc;
            height: 100vh;
            width: 100vw;
            display: flex;
            align-items: center;
            justify-content: center;
            overflow: hidden; /* Strict no-scroll */
            /* Subtle background pattern often seen in SaaS dashboards */
            background-image: radial-gradient(#e2e8f0 0.5px, transparent 0.5px);
            background-size: 24px 24px;
        }

        .container {
            background: #ffffff;
            width: 90%;
            max-width: 500px;
            padding: 3.5rem 2.5rem;
            border-radius: 30px;
            text-align: center;
            /* Layered Box Shadow for depth */
            box-shadow:  0 20px 25px -5px rgba(0, 0, 0, 0.05), 0 10px 10px -5px rgba(0, 0, 0, 0.02),  0 4px 6px -1px rgba(0, 0, 0, 0.1);
            border: 1px solid rgba(255, 255, 255, 0.8);
        }

        .welcome-badge {
            display: inline-block;
            background: #e0e7ff;
            color: #4f46e5;
            padding: 6px 16px;
            border-radius: 100px;
            font-size: 0.8rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 1px;
            margin-bottom: 1.5rem;
        }

        h1 {
            color:  #1e293b;
            font-size: 2.2rem;
            font-weight: 800;
            margin-bottom: 1rem;
            line-height: 1.2;
        }

        p {
            color:  #64748b;
            font-size: 1rem;
            line-height: 1.6;
            margin-bottom: 2.5rem;
        }

        .action-area {
            display: flex;
            flex-direction: column;
            gap: 12px;
        }

        .btn {
            padding: 14px 24px;
            border-radius: 12px;
            font-weight: 600;
            font-size: 1rem;
            cursor: pointer;
            transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1);
            text-decoration: none;
            display: block;
        }

        .btn-login {
            background-color:  #1e293b;
            color: white;
            border: none;
            box-shadow: 0 4px 14px 0 rgba(79, 70, 229, 0.3);
        }

        .btn-login:hover {
            background-color: #4338ca;
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(79, 70, 229, 0.4);
        }

        .btn-register {
            background-color: white;
            color:  #1e293b;
            border: 2px solid #e2e8f0;
        }

        .btn-register:hover {
            background-color: #f1f5f9;
            border-color: #cbd5e1;
            transform: translateY(-2px);
        }

        .footer-note {
            margin-top: 2rem;
            font-size: 0.75rem;
            color: #94a3b8;
        }
    </style>