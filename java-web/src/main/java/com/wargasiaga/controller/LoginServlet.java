package com.wargasiaga.controller;

import com.wargasiaga.dao.OfficerDAO;
import com.wargasiaga.model.Officer;

import javax.servlet.ServletException;
import javax.servlet.annotation.WebServlet;
import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import javax.servlet.http.HttpSession;
import java.io.IOException;

/**
 * Servlet Pengendali Autentikasi Login & Logout Satgas.
 * Dipegang oleh Anggota 3.
 */
@WebServlet(name = "LoginServlet", urlPatterns = {"/Login", "/login", "/Logout", "/logout"})
public class LoginServlet extends HttpServlet {

    private OfficerDAO officerDAO;

    @Override
    public void init() throws ServletException {
        this.officerDAO = new OfficerDAO();
    }

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {

        String uri = request.getRequestURI();
        String action = request.getParameter("action");

        // Proses Logout
        if ("logout".equalsIgnoreCase(action) || uri.endsWith("Logout") || uri.endsWith("logout")) {
            HttpSession session = request.getSession(false);
            if (session != null) {
                session.invalidate();
            }
            response.sendRedirect("login.jsp?logout=1");
            return;
        }

        // Tampilkan halaman login
        request.getRequestDispatcher("login.jsp").forward(request, response);
    }

    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        request.setCharacterEncoding("UTF-8");

        String user = request.getParameter("username");
        if (user == null || user.trim().isEmpty()) {
            user = request.getParameter("email");
        }
        String pass = request.getParameter("password");

        Officer officer = officerDAO.validateOfficer(user, pass);

        if (officer != null) {
            HttpSession session = request.getSession(true);
            session.setAttribute("officer", officer);
            session.setAttribute("adminUser", officer.getUsername());
            response.sendRedirect(request.getContextPath() + "/Petugas");
        } else {
            response.sendRedirect("login.jsp?error=1");
        }
    }
}
